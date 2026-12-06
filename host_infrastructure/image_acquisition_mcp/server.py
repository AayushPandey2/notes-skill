from __future__ import annotations

import asyncio
import contextvars
import fcntl
import hashlib
import io
import ipaddress
import json
import os
import re
import secrets
import socket
import ssl
import stat
import struct
import time
import warnings
from collections import Counter, deque
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, AsyncIterator, Iterable, Literal
from urllib.parse import urljoin, urlsplit

import httpcore
import httpx
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field


def _read_limit(name: str, default: int, *, minimum: int, maximum: int) -> int:
    raw = os.environ.get(name)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise RuntimeError(f"{name} must be an integer.") from exc
    if value < minimum or value > maximum:
        raise RuntimeError(f"{name} must be between {minimum} and {maximum}.")
    return value


SERVER_NAME = "scriptorium_image_acquisition_mcp"
TOOL_NAME = "acquire_existing_image"
DESTINATIONS_ENV = "SCRIPTORIUM_IMAGE_DESTINATIONS_JSON"
MAX_DOWNLOAD_BYTES = 10 * 1024 * 1024
DEFAULT_MIN_IMAGE_WIDTH = 400
DEFAULT_MIN_IMAGE_HEIGHT = 250
MAX_IMAGE_WIDTH = 12_000
MAX_IMAGE_HEIGHT = 12_000
MAX_IMAGE_PIXELS = 40_000_000
MAX_REDIRECTS = 4
CONNECT_TIMEOUT_SECONDS = 5.0
READ_TIMEOUT_SECONDS = 15.0
TOTAL_TIMEOUT_SECONDS = 25.0
MAX_CONCURRENT_REQUESTS = _read_limit("SCRIPTORIUM_IMAGE_MAX_CONCURRENT", 2, minimum=1, maximum=4)
MAX_REQUESTS_PER_WINDOW = _read_limit("SCRIPTORIUM_IMAGE_REQUESTS_PER_MINUTE", 12, minimum=1, maximum=60)
RATE_LIMIT_WINDOW_SECONDS = 60.0
MAX_PROCESS_DOWNLOAD_BYTES = _read_limit(
    "SCRIPTORIUM_IMAGE_PROCESS_BYTES",
    50 * 1024 * 1024,
    minimum=MAX_DOWNLOAD_BYTES,
    maximum=250 * 1024 * 1024,
)
MAX_PROCESS_DECODED_PIXELS = _read_limit(
    "SCRIPTORIUM_IMAGE_PROCESS_PIXELS",
    100_000_000,
    minimum=MAX_IMAGE_PIXELS,
    maximum=500_000_000,
)
MAX_IDENTICAL_DOWNLOADS = _read_limit("SCRIPTORIUM_IMAGE_MAX_IDENTICAL", 2, minimum=1, maximum=5)
MAX_STAGING_BYTES = _read_limit(
    "SCRIPTORIUM_IMAGE_STAGING_BYTES",
    100 * 1024 * 1024,
    minimum=MAX_DOWNLOAD_BYTES,
    maximum=1024 * 1024 * 1024,
)
SAFE_ASSET_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
ALLOWED_FORMATS = {
    "PNG": ("image/png", ".png"),
    "JPEG": ("image/jpeg", ".jpg"),
    "WEBP": ("image/webp", ".webp"),
}
REDIRECT_STATUSES = {301, 302, 303, 307, 308}

Image.MAX_IMAGE_PIXELS = MAX_IMAGE_PIXELS

mcp = MCPServer(SERVER_NAME)


FailureCategory = Literal[
    "source_not_permitted",
    "destination_not_permitted",
    "network_unavailable",
    "unsupported_media_type",
    "file_too_large",
    "invalid_image",
    "redirect_rejected",
    "storage_failure",
    "resource_limit",
    "timeout",
    "internal_error",
]


class AcquisitionResult(BaseModel):
    status: Literal["success", "failure"]
    resolved_source_url: str | None = None
    source_page_url: str | None = None
    local_relative_path: str | None = None
    actual_media_type: str | None = None
    size_bytes: int | None = None
    content_hash: str | None = None
    image_width: int | None = None
    image_height: int | None = None
    license_metadata: str | None = None
    creator_metadata: str | None = None
    redirect_information: list[str] | None = None
    failure_category: FailureCategory | None = None
    safe_error_message: str | None = None
    retryable: bool | None = None


@dataclass(frozen=True)
class ValidatedImage:
    data: bytes
    media_type: str
    extension: str
    width: int
    height: int


@dataclass(frozen=True)
class DownloadedBytes:
    data: bytes
    resolved_url: str
    redirects: list[str]


@dataclass(frozen=True)
class ValidatedDestination:
    hostname: str
    port: int
    addresses: tuple[str, ...]


class AcquisitionFailure(Exception):
    def __init__(self, category: FailureCategory, message: str, *, retryable: bool = False) -> None:
        super().__init__(message)
        self.category = category
        self.safe_message = message
        self.retryable = retryable


class ResourceGovernor:
    """Conservative per-process limits for the single-user stdio workflow."""

    def __init__(self) -> None:
        self._semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)
        self._lock = asyncio.Lock()
        self._request_times: deque[float] = deque()
        self._downloaded_bytes = 0
        self._decoded_pixels = 0
        self._content_counts: Counter[str] = Counter()

    async def admit_request(self) -> None:
        now = time.monotonic()
        async with self._lock:
            while self._request_times and now - self._request_times[0] >= RATE_LIMIT_WINDOW_SECONDS:
                self._request_times.popleft()
            if len(self._request_times) >= MAX_REQUESTS_PER_WINDOW:
                raise AcquisitionFailure(
                    "resource_limit",
                    "The acquisition request rate limit has been reached; wait before retrying.",
                    retryable=True,
                )
            self._request_times.append(now)

    async def charge_download_bytes(self, size: int) -> None:
        async with self._lock:
            self._downloaded_bytes += size
            if self._downloaded_bytes > MAX_PROCESS_DOWNLOAD_BYTES:
                raise AcquisitionFailure(
                    "resource_limit",
                    "The acquisition run has reached its aggregate download limit.",
                    retryable=False,
                )

    async def record_content_identity(self, data: bytes) -> None:
        content_hash = hashlib.sha256(data).hexdigest()
        async with self._lock:
            self._content_counts[content_hash] += 1
            if self._content_counts[content_hash] > MAX_IDENTICAL_DOWNLOADS:
                raise AcquisitionFailure(
                    "resource_limit",
                    "The same image has already been acquired the maximum permitted number of times in this run.",
                    retryable=False,
                )

    async def record_decoded_image(self, image: ValidatedImage) -> None:
        pixels = image.width * image.height
        async with self._lock:
            self._decoded_pixels += pixels
            if self._decoded_pixels > MAX_PROCESS_DECODED_PIXELS:
                raise AcquisitionFailure(
                    "resource_limit",
                    "The acquisition run has reached its aggregate decoded-image limit.",
                    retryable=False,
                )

    def slot(self) -> asyncio.Semaphore:
        return self._semaphore


RESOURCE_GOVERNOR = ResourceGovernor()
_RECORD_DOWNLOAD_IDENTITY: contextvars.ContextVar[bool] = contextvars.ContextVar("_RECORD_DOWNLOAD_IDENTITY", default=True)


def _failure(category: FailureCategory, message: str, *, retryable: bool = False) -> AcquisitionResult:
    return AcquisitionResult(
        status="failure",
        failure_category=category,
        safe_error_message=message,
        retryable=retryable,
    )


def _is_public_ip(address: str) -> bool:
    ip = ipaddress.ip_address(address)
    return ip.is_global and not any(
        (
            ip.is_private,
            ip.is_loopback,
            ip.is_link_local,
            ip.is_multicast,
            ip.is_reserved,
            ip.is_unspecified,
        )
    )


async def _validate_public_url(source_url: str, *, redirect: bool = False) -> ValidatedDestination:
    try:
        parsed = urlsplit(source_url)
    except ValueError as exc:
        category: FailureCategory = "redirect_rejected" if redirect else "source_not_permitted"
        raise AcquisitionFailure(category, "The source URL is malformed.") from exc

    category = "redirect_rejected" if redirect else "source_not_permitted"
    if parsed.scheme.lower() != "https":
        raise AcquisitionFailure(category, "Only HTTPS image sources are permitted.")
    if parsed.username or parsed.password or parsed.fragment:
        raise AcquisitionFailure(category, "Credentials and fragments are not permitted in source URLs.")
    if not parsed.hostname:
        raise AcquisitionFailure(category, "The source URL must include a hostname.")
    try:
        port = parsed.port or 443
    except ValueError as exc:
        raise AcquisitionFailure(category, "The source URL contains an invalid port.") from exc
    if port != 443:
        raise AcquisitionFailure(category, "Only the default HTTPS port is permitted.")

    hostname = parsed.hostname.rstrip(".")
    try:
        hostname = hostname.encode("idna").decode("ascii")
    except UnicodeError as exc:
        raise AcquisitionFailure(category, "The source hostname is invalid.") from exc
    try:
        literal = ipaddress.ip_address(hostname)
    except ValueError:
        literal = None
    if literal is not None:
        if not _is_public_ip(str(literal)):
            raise AcquisitionFailure(category, "The source resolves to a prohibited network address.")
        return ValidatedDestination(hostname=hostname, port=port, addresses=(str(literal),))

    try:
        answers = await asyncio.to_thread(
            socket.getaddrinfo,
            hostname,
            port,
            type=socket.SOCK_STREAM,
            proto=socket.IPPROTO_TCP,
        )
    except socket.gaierror as exc:
        raise AcquisitionFailure("network_unavailable", "The source hostname could not be resolved.", retryable=True) from exc

    addresses = {str(ipaddress.ip_address(answer[4][0])) for answer in answers}
    if not addresses or any(not _is_public_ip(address) for address in addresses):
        raise AcquisitionFailure(category, "The source resolves to a prohibited network address.")
    return ValidatedDestination(hostname=hostname, port=port, addresses=tuple(sorted(addresses)))


def _validate_connected_peer(response: httpx.Response, destination: ValidatedDestination) -> None:
    network_stream = response.extensions.get("network_stream")
    peer = network_stream.get_extra_info("server_addr") if network_stream is not None else None
    if not peer or not isinstance(peer, tuple) or not peer:
        raise AcquisitionFailure("source_not_permitted", "The connected peer address could not be verified.")
    try:
        peer_address = str(ipaddress.ip_address(str(peer[0])))
    except ValueError as exc:
        raise AcquisitionFailure("source_not_permitted", "The connected peer address is invalid.") from exc
    if peer_address not in destination.addresses:
        raise AcquisitionFailure("source_not_permitted", "The connection did not reach the validated destination.")


class PinnedNetworkBackend(httpcore.AsyncNetworkBackend):
    """Connect only to addresses frozen by the immediately preceding validation."""

    def __init__(
        self,
        destination: ValidatedDestination,
        delegate: httpcore.AsyncNetworkBackend | None = None,
    ) -> None:
        self.destination = destination
        self.delegate = delegate or httpcore.AnyIOBackend()

    async def connect_tcp(
        self,
        host: str,
        port: int,
        timeout: float | None = None,
        local_address: str | None = None,
        socket_options: Iterable[tuple[int, int, int | bytes | bytearray] | tuple[int, int, None, int]] | None = None,
    ) -> httpcore.AsyncNetworkStream:
        normalized_host = host.rstrip(".").lower()
        if normalized_host != self.destination.hostname.lower() or port != self.destination.port:
            raise httpcore.ConnectError("The transport attempted an unvalidated destination.")
        last_error: Exception | None = None
        for address in self.destination.addresses:
            if not _is_public_ip(address):
                raise httpcore.ConnectError("The pinned destination is no longer permitted.")
            try:
                return await self.delegate.connect_tcp(
                    address,
                    port,
                    timeout=timeout,
                    local_address=local_address,
                    socket_options=socket_options,
                )
            except (httpcore.ConnectError, httpcore.ConnectTimeout) as exc:
                last_error = exc
        if last_error is not None:
            raise last_error
        raise httpcore.ConnectError("No validated destination address is available.")

    async def connect_unix_socket(
        self,
        path: str,
        timeout: float | None = None,
        socket_options: Iterable[tuple[int, int, int | bytes | bytearray] | tuple[int, int, None, int]] | None = None,
    ) -> httpcore.AsyncNetworkStream:
        raise httpcore.ConnectError("Unix sockets are not permitted by this transport.")

    async def sleep(self, seconds: float) -> None:
        await self.delegate.sleep(seconds)


class _PinnedResponseStream(httpx.AsyncByteStream):
    def __init__(self, stream: AsyncIterator[bytes]) -> None:
        self._stream = stream

    async def __aiter__(self) -> AsyncIterator[bytes]:
        async for part in self._stream:
            yield part

    async def aclose(self) -> None:
        close = getattr(self._stream, "aclose", None)
        if close is not None:
            await close()


class PinnedAsyncHTTPTransport(httpx.AsyncBaseTransport):
    """HTTPX transport backed by a one-origin, address-pinned httpcore pool."""

    def __init__(
        self,
        destination: ValidatedDestination,
        *,
        network_backend: httpcore.AsyncNetworkBackend | None = None,
        ssl_context: ssl.SSLContext | None = None,
    ) -> None:
        context = ssl_context or httpx.create_ssl_context(verify=True, trust_env=False)
        self.ssl_context = context
        self.network_backend = PinnedNetworkBackend(destination, network_backend)
        self._pool = httpcore.AsyncConnectionPool(
            ssl_context=context,
            max_connections=1,
            max_keepalive_connections=0,
            http1=True,
            http2=False,
            retries=0,
            network_backend=self.network_backend,
        )

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        core_request = httpcore.Request(
            method=request.method,
            url=httpcore.URL(
                scheme=request.url.raw_scheme,
                host=request.url.raw_host,
                port=request.url.port,
                target=request.url.raw_path,
            ),
            headers=request.headers.raw,
            content=request.stream,
            extensions=request.extensions,
        )
        response = await self._pool.handle_async_request(core_request)
        return httpx.Response(
            status_code=response.status,
            headers=response.headers,
            stream=_PinnedResponseStream(response.stream),
            extensions=response.extensions,
        )

    async def aclose(self) -> None:
        await self._pool.aclose()


def _transport_for_destination(destination: ValidatedDestination) -> httpx.AsyncBaseTransport:
    return PinnedAsyncHTTPTransport(destination)


def _is_certificate_error(exc: BaseException) -> bool:
    current: BaseException | None = exc
    seen: set[int] = set()
    while current is not None and id(current) not in seen:
        seen.add(id(current))
        if isinstance(current, ssl.SSLCertVerificationError):
            return True
        message = str(current).lower()
        if (
            "certificate verify" in message
            or "certificate mismatch" in message
            or "hostname mismatch" in message
            or "untrusted certificate" in message
        ):
            return True
        current = current.__cause__ or current.__context__
    return False


async def _download_image(source_url: str) -> DownloadedBytes:
    current_url = source_url
    redirects: list[str] = []
    timeout = httpx.Timeout(
        connect=CONNECT_TIMEOUT_SECONDS,
        read=READ_TIMEOUT_SECONDS,
        write=READ_TIMEOUT_SECONDS,
        pool=CONNECT_TIMEOUT_SECONDS,
    )
    headers = {
        "Accept": "image/png,image/jpeg,image/webp;q=0.9",
        "Accept-Encoding": "identity",
        "User-Agent": "ScriptoriumImageAcquisition/0.1 (+constrained educational raster transport)",
    }
    try:
        async with asyncio.timeout(TOTAL_TIMEOUT_SECONDS):
            for redirect_count in range(MAX_REDIRECTS + 1):
                await RESOURCE_GOVERNOR.admit_request()
                destination = await _validate_public_url(current_url, redirect=redirect_count > 0)
                transport = _transport_for_destination(destination)
                async with httpx.AsyncClient(
                    follow_redirects=False,
                    timeout=timeout,
                    trust_env=False,
                    headers=headers,
                    transport=transport,
                ) as client:
                    async with client.stream("GET", current_url) as response:
                        _validate_connected_peer(response, destination)
                        if response.status_code in REDIRECT_STATUSES:
                            location = response.headers.get("location")
                            if not location or redirect_count >= MAX_REDIRECTS:
                                raise AcquisitionFailure("redirect_rejected", "The redirect chain is missing a target or is too long.")
                            next_url = urljoin(current_url, location)
                            redirects.append(next_url)
                            current_url = next_url
                            continue
                        if response.status_code != 200:
                            retryable = response.status_code in {408, 425, 429} or response.status_code >= 500
                            category: FailureCategory = "network_unavailable" if retryable else "source_not_permitted"
                            raise AcquisitionFailure(category, f"The image source returned HTTP {response.status_code}.", retryable=retryable)
                        encoding = response.headers.get("content-encoding", "identity").strip().lower()
                        if encoding not in {"", "identity"}:
                            raise AcquisitionFailure("unsupported_media_type", "Compressed HTTP response bodies are not accepted.")
                        declared_length = response.headers.get("content-length")
                        if declared_length:
                            try:
                                if int(declared_length) > MAX_DOWNLOAD_BYTES:
                                    raise AcquisitionFailure("file_too_large", "The image exceeds the maximum permitted download size.")
                            except ValueError:
                                raise AcquisitionFailure("invalid_image", "The source returned an invalid content length.")
                        chunks: list[bytes] = []
                        size = 0
                        async for chunk in response.aiter_raw():
                            size += len(chunk)
                            await RESOURCE_GOVERNOR.charge_download_bytes(len(chunk))
                            if size > MAX_DOWNLOAD_BYTES:
                                raise AcquisitionFailure("file_too_large", "The image exceeds the maximum permitted download size.")
                            chunks.append(chunk)
                        if not chunks:
                            raise AcquisitionFailure("invalid_image", "The source returned an empty response.")
                        data = b"".join(chunks)
                        if _RECORD_DOWNLOAD_IDENTITY.get():
                            await RESOURCE_GOVERNOR.record_content_identity(data)
                        return DownloadedBytes(data=data, resolved_url=str(response.url), redirects=redirects)
    except TimeoutError as exc:
        raise AcquisitionFailure("timeout", "The image request exceeded the total time limit.", retryable=True) from exc
    except httpx.TimeoutException as exc:
        raise AcquisitionFailure("timeout", "The image request timed out.", retryable=True) from exc
    except httpx.ConnectError as exc:
        if _is_certificate_error(exc):
            raise AcquisitionFailure("source_not_permitted", "TLS certificate verification failed.", retryable=False) from exc
        raise AcquisitionFailure("network_unavailable", "The image source could not be reached.", retryable=True) from exc
    except httpx.NetworkError as exc:
        raise AcquisitionFailure("network_unavailable", "The image source could not be reached.", retryable=True) from exc
    except httpcore.TimeoutException as exc:
        raise AcquisitionFailure("timeout", "The image request timed out.", retryable=True) from exc
    except httpcore.ConnectError as exc:
        if _is_certificate_error(exc):
            raise AcquisitionFailure("source_not_permitted", "TLS certificate verification failed.", retryable=False) from exc
        raise AcquisitionFailure("network_unavailable", "The image source could not be reached.", retryable=True) from exc
    except httpcore.NetworkError as exc:
        raise AcquisitionFailure("network_unavailable", "The image source could not be reached.", retryable=True) from exc

    raise AcquisitionFailure("redirect_rejected", "The redirect chain did not resolve to an image.")


def _validate_no_trailing_content(data: bytes, image_format: str) -> None:
    if image_format == "PNG" and not data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82"):
        raise AcquisitionFailure("invalid_image", "The PNG has trailing or incomplete content.")
    if image_format == "JPEG" and not data.endswith(b"\xff\xd9"):
        raise AcquisitionFailure("invalid_image", "The JPEG has trailing or incomplete content.")
    if image_format == "WEBP":
        if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
            raise AcquisitionFailure("invalid_image", "The WebP container is malformed.")
        declared_size = struct.unpack("<I", data[4:8])[0] + 8
        if declared_size != len(data):
            raise AcquisitionFailure("invalid_image", "The WebP has trailing or incomplete content.")


def _validate_image(data: bytes, expected_media_type: str | None) -> ValidatedImage:
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(io.BytesIO(data)) as candidate:
                candidate.verify()
            with Image.open(io.BytesIO(data)) as image:
                image_format = image.format or ""
                if image_format not in ALLOWED_FORMATS:
                    raise AcquisitionFailure("unsupported_media_type", "Only PNG, JPEG, and WebP raster images are permitted.")
                if getattr(image, "n_frames", 1) != 1:
                    raise AcquisitionFailure("unsupported_media_type", "Animated images are not permitted.")
                width, height = image.size
                if width < 1 or height < 1:
                    raise AcquisitionFailure("invalid_image", "The image dimensions are invalid.")
                min_width = _read_limit(
                    "SCRIPTORIUM_IMAGE_MIN_WIDTH",
                    DEFAULT_MIN_IMAGE_WIDTH,
                    minimum=0,
                    maximum=MAX_IMAGE_WIDTH,
                )
                min_height = _read_limit(
                    "SCRIPTORIUM_IMAGE_MIN_HEIGHT",
                    DEFAULT_MIN_IMAGE_HEIGHT,
                    minimum=0,
                    maximum=MAX_IMAGE_HEIGHT,
                )
                if width < min_width or height < min_height:
                    raise AcquisitionFailure(
                        "invalid_image",
                        f"The image dimensions ({width}x{height}) are below the minimum permitted size ({min_width}x{min_height}).",
                    )
                if width > MAX_IMAGE_WIDTH or height > MAX_IMAGE_HEIGHT or width * height > MAX_IMAGE_PIXELS:
                    raise AcquisitionFailure("file_too_large", "The decoded image dimensions exceed permitted limits.")
                image.load()
    except AcquisitionFailure:
        raise
    except (Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
        raise AcquisitionFailure("file_too_large", "The decoded image dimensions exceed permitted limits.") from exc
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise AcquisitionFailure("invalid_image", "The response did not decode as a valid permitted image.") from exc

    media_type, extension = ALLOWED_FORMATS[image_format]
    if expected_media_type is not None and expected_media_type.lower() != media_type:
        raise AcquisitionFailure("unsupported_media_type", "The decoded image type does not match the expected media type.")
    _validate_no_trailing_content(data, image_format)
    return ValidatedImage(data=data, media_type=media_type, extension=extension, width=width, height=height)


def _load_destination(destination_id: str) -> Path:
    raw = os.environ.get(DESTINATIONS_ENV)
    if not raw:
        raise AcquisitionFailure("destination_not_permitted", "No approved staging destinations are configured.")
    try:
        destinations = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise AcquisitionFailure("destination_not_permitted", "The staging destination configuration is invalid.") from exc
    if not isinstance(destinations, dict) or destination_id not in destinations:
        raise AcquisitionFailure("destination_not_permitted", "The requested staging destination is not approved.")
    configured = destinations[destination_id]
    if not isinstance(configured, str) or not os.path.isabs(configured):
        raise AcquisitionFailure("destination_not_permitted", "The approved staging destination is invalid.")
    return Path(configured)


def _open_verified_directory(path: Path) -> int:
    try:
        metadata = path.lstat()
        if not stat.S_ISDIR(metadata.st_mode) or stat.S_ISLNK(metadata.st_mode):
            raise AcquisitionFailure("destination_not_permitted", "The staging destination is not a permitted directory.")
        return os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except AcquisitionFailure:
        raise
    except OSError as exc:
        raise AcquisitionFailure("storage_failure", "The staging destination could not be opened.", retryable=True) from exc


def _write_all(fd: int, data: bytes) -> None:
    view = memoryview(data)
    while view:
        written = os.write(fd, view)
        if written <= 0:
            raise OSError("short write")
        view = view[written:]


def _find_existing_asset_by_hash(destination_root: Path, expected_sha256: str) -> str | None:
    root_fd = _open_verified_directory(destination_root)
    assets_fd: int | None = None
    try:
        try:
            assets_fd = os.open("assets", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=root_fd)
        except OSError as exc:
            raise AcquisitionFailure(
                "storage_failure",
                "The approved assets staging directory could not be opened.",
                retryable=True,
            ) from exc
        with os.scandir(assets_fd) as entries:
            for entry in entries:
                if entry.name.startswith(".") or entry.name.endswith(".part"):
                    continue
                metadata = entry.stat(follow_symlinks=False)
                if not stat.S_ISREG(metadata.st_mode):
                    continue
                file_fd = os.open(entry.name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=assets_fd)
                try:
                    hasher = hashlib.sha256()
                    while True:
                        chunk = os.read(file_fd, 65536)
                        if not chunk:
                            break
                        hasher.update(chunk)
                    if hasher.hexdigest() == expected_sha256:
                        return f"assets/{entry.name}"
                finally:
                    os.close(file_fd)
        return None
    except AcquisitionFailure:
        raise
    except OSError as exc:
        raise AcquisitionFailure(
            "storage_failure",
            "Existing staged assets could not be inspected.",
            retryable=True,
        ) from exc
    finally:
        if assets_fd is not None:
            os.close(assets_fd)
        os.close(root_fd)


def _persist_atomic(destination_root: Path, asset_name: str, image: ValidatedImage) -> str:
    if not SAFE_ASSET_NAME.fullmatch(asset_name):
        raise AcquisitionFailure(
            "destination_not_permitted",
            "asset_name must contain only lowercase letters, digits, and internal hyphens (1–64 characters).",
        )

    root_fd = _open_verified_directory(destination_root)
    assets_fd: int | None = None
    quota_fd: int | None = None
    owned_temp_name: str | None = None
    linked_final_name: str | None = None
    completed = False
    try:
        try:
            assets_fd = os.open("assets", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=root_fd)
        except OSError as exc:
            raise AcquisitionFailure("storage_failure", "The approved assets staging directory could not be opened.", retryable=True) from exc

        try:
            quota_fd = os.open(
                ".scriptorium-quota.lock",
                os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW,
                0o600,
                dir_fd=root_fd,
            )
            fcntl.flock(quota_fd, fcntl.LOCK_EX)
            staging_bytes = 0
            seen_files: set[tuple[int, int]] = set()
            with os.scandir(assets_fd) as entries:
                for entry in entries:
                    metadata = entry.stat(follow_symlinks=False)
                    if stat.S_ISREG(metadata.st_mode):
                        identity = (metadata.st_dev, metadata.st_ino)
                        if identity not in seen_files:
                            seen_files.add(identity)
                            staging_bytes += metadata.st_size
            if staging_bytes + len(image.data) > MAX_STAGING_BYTES:
                raise AcquisitionFailure(
                    "resource_limit",
                    "The approved staging destination has reached its storage limit.",
                    retryable=False,
                )
        except AcquisitionFailure:
            raise
        except OSError as exc:
            raise AcquisitionFailure("storage_failure", "The staging quota could not be verified.", retryable=True) from exc

        for _ in range(20):
            token = secrets.token_hex(4)
            candidate_temp_name = f".{asset_name}-{token}.part"
            final_name = f"{asset_name}-{token}{image.extension}"
            try:
                temp_fd = os.open(
                    candidate_temp_name,
                    os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                    0o600,
                    dir_fd=assets_fd,
                )
            except FileExistsError:
                continue
            owned_temp_name = candidate_temp_name
            try:
                _write_all(temp_fd, image.data)
                os.fsync(temp_fd)
            finally:
                os.close(temp_fd)
            try:
                os.link(
                    owned_temp_name,
                    final_name,
                    src_dir_fd=assets_fd,
                    dst_dir_fd=assets_fd,
                    follow_symlinks=False,
                )
                linked_final_name = final_name
            except FileExistsError:
                os.unlink(owned_temp_name, dir_fd=assets_fd)
                owned_temp_name = None
                continue
            os.unlink(owned_temp_name, dir_fd=assets_fd)
            owned_temp_name = None
            os.fsync(assets_fd)
            completed = True
            return f"assets/{final_name}"
        raise AcquisitionFailure("storage_failure", "A collision-free asset name could not be allocated.", retryable=True)
    except AcquisitionFailure:
        raise
    except OSError as exc:
        raise AcquisitionFailure("storage_failure", "The image could not be persisted atomically.", retryable=True) from exc
    finally:
        if not completed and linked_final_name is not None and assets_fd is not None:
            try:
                os.unlink(linked_final_name, dir_fd=assets_fd)
            except OSError:
                pass
        if owned_temp_name is not None and assets_fd is not None:
            try:
                os.unlink(owned_temp_name, dir_fd=assets_fd)
            except OSError:
                pass
        if assets_fd is not None:
            os.close(assets_fd)
        if quota_fd is not None:
            try:
                fcntl.flock(quota_fd, fcntl.LOCK_UN)
            finally:
                os.close(quota_fd)
        os.close(root_fd)


@mcp.tool(
    name=TOOL_NAME,
    title="Acquire an existing educational raster image",
    annotations=ToolAnnotations(
        read_only_hint=False,
        destructive_hint=False,
        idempotent_hint=False,
        open_world_hint=True,
    ),
)
async def acquire_existing_image(
    source_url: Annotated[str, Field(min_length=10, max_length=2048, description="Direct HTTPS URL of an existing public raster image.")],
    asset_name: Annotated[str, Field(min_length=1, max_length=64, description="Safe lowercase logical name using letters, digits, and hyphens only.")],
    approved_staging_destination: Annotated[
        str,
        Field(min_length=1, max_length=128, description="Opaque host-approved staging destination identifier; never a filesystem path."),
    ],
    source_page_url: Annotated[
        str | None,
        Field(max_length=2048, description="Optional public source page URL retained as provenance; it is not fetched."),
    ] = None,
    expected_media_type: Annotated[
        Literal["image/png", "image/jpeg", "image/webp"] | None,
        Field(description="Optional expected decoded raster media type."),
    ] = None,
) -> AcquisitionResult:
    """Acquire one existing public raster image into a preapproved staging root.

    The host enforces HTTPS public-network destinations, redirect validation, size and
    decoded-resource limits, full raster decoding, path confinement, non-overwrite,
    and atomic persistence. This tool does not assess copyright, scientific accuracy,
    or educational suitability and does not accept credentials, headers, programs,
    arbitrary paths, SVG, animation, or non-image content.
    """
    try:
        async with RESOURCE_GOVERNOR.slot():
            destination_root = _load_destination(approved_staging_destination)
            if source_page_url is not None:
                await _validate_public_url(source_page_url)
            token = _RECORD_DOWNLOAD_IDENTITY.set(False)
            try:
                downloaded = await _download_image(source_url)
            finally:
                _RECORD_DOWNLOAD_IDENTITY.reset(token)
            image = await asyncio.to_thread(_validate_image, downloaded.data, expected_media_type)
            content_hash_hex = hashlib.sha256(image.data).hexdigest()
            existing_relative_path = await asyncio.to_thread(_find_existing_asset_by_hash, destination_root, content_hash_hex)
            if existing_relative_path is not None:
                return AcquisitionResult(
                    status="success",
                    resolved_source_url=downloaded.resolved_url,
                    source_page_url=source_page_url,
                    local_relative_path=existing_relative_path,
                    actual_media_type=image.media_type,
                    size_bytes=len(image.data),
                    content_hash=f"sha256:{content_hash_hex}",
                    image_width=image.width,
                    image_height=image.height,
                    license_metadata=None,
                    creator_metadata=None,
                    redirect_information=downloaded.redirects,
                )
            await RESOURCE_GOVERNOR.record_content_identity(downloaded.data)
            await RESOURCE_GOVERNOR.record_decoded_image(image)
            relative_path = await asyncio.to_thread(_persist_atomic, destination_root, asset_name, image)
            return AcquisitionResult(
                status="success",
                resolved_source_url=downloaded.resolved_url,
                source_page_url=source_page_url,
                local_relative_path=relative_path,
                actual_media_type=image.media_type,
                size_bytes=len(image.data),
                content_hash=f"sha256:{content_hash_hex}",
                image_width=image.width,
                image_height=image.height,
                license_metadata=None,
                creator_metadata=None,
                redirect_information=downloaded.redirects,
            )
    except AcquisitionFailure as exc:
        return _failure(exc.category, exc.safe_message, retryable=exc.retryable)
    except Exception:
        return _failure("internal_error", "The acquisition service encountered an internal error.", retryable=False)


if __name__ == "__main__":
    mcp.run()
