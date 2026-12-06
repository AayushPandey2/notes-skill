from __future__ import annotations

import io
import json
import asyncio
import socket
import ssl
from pathlib import Path
from urllib.parse import urlsplit

import httpcore
import httpx
import pytest
from mcp import Client
from PIL import Image

import server


def _image_bytes(image_format: str, size: tuple[int, int] = (32, 24)) -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", size, color=(30, 90, 150)).save(buffer, format=image_format)
    return buffer.getvalue()


def _configure_destination(monkeypatch: pytest.MonkeyPatch, root: Path) -> None:
    (root / "assets").mkdir(parents=True)
    monkeypatch.setenv(server.DESTINATIONS_ENV, json.dumps({"scriptorium-eval": str(root)}))


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture(autouse=True)
def reset_resource_governor(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(server, "RESOURCE_GOVERNOR", server.ResourceGovernor())
    monkeypatch.setenv("SCRIPTORIUM_IMAGE_MIN_WIDTH", "0")
    monkeypatch.setenv("SCRIPTORIUM_IMAGE_MIN_HEIGHT", "0")


class RecordingStream(httpcore.AsyncNetworkStream):
    def __init__(self, peer: str = "1.1.1.1", tls_error: Exception | None = None) -> None:
        self.peer = peer
        self.tls_error = tls_error
        self.tls_hostnames: list[str | None] = []
        self.writes: list[bytes] = []
        self._response = b"HTTP/1.1 200 OK\r\nContent-Length: 0\r\nConnection: close\r\n\r\n"

    async def read(self, max_bytes: int, timeout: float | None = None) -> bytes:
        data, self._response = self._response[:max_bytes], self._response[max_bytes:]
        return data

    async def write(self, buffer: bytes, timeout: float | None = None) -> None:
        self.writes.append(buffer)

    async def aclose(self) -> None:
        return None

    async def start_tls(
        self,
        ssl_context: ssl.SSLContext,
        server_hostname: str | None = None,
        timeout: float | None = None,
    ) -> httpcore.AsyncNetworkStream:
        self.tls_hostnames.append(server_hostname)
        if self.tls_error is not None:
            raise self.tls_error
        return self

    def get_extra_info(self, info: str) -> object:
        if info == "server_addr":
            return (self.peer, 443)
        return None


class RecordingBackend(httpcore.AsyncNetworkBackend):
    def __init__(self, stream: RecordingStream | None = None) -> None:
        self.stream = stream or RecordingStream()
        self.connections: list[tuple[str, int]] = []

    async def connect_tcp(
        self,
        host: str,
        port: int,
        timeout: float | None = None,
        local_address: str | None = None,
        socket_options: object = None,
    ) -> httpcore.AsyncNetworkStream:
        self.connections.append((host, port))
        return self.stream

    async def connect_unix_socket(self, path: str, timeout: float | None = None, socket_options: object = None) -> httpcore.AsyncNetworkStream:
        raise AssertionError("Unix sockets must not be used")

    async def sleep(self, seconds: float) -> None:
        return None


class TimeoutBackend(RecordingBackend):
    async def connect_tcp(
        self,
        host: str,
        port: int,
        timeout: float | None = None,
        local_address: str | None = None,
        socket_options: object = None,
    ) -> httpcore.AsyncNetworkStream:
        self.connections.append((host, port))
        raise httpcore.ConnectTimeout("controlled timeout")


class InterruptedBody(httpx.AsyncByteStream):
    async def __aiter__(self):
        yield b"partial"
        raise httpx.ReadError("controlled interrupted transfer")


class BytesBody(httpx.AsyncByteStream):
    def __init__(self, data: bytes) -> None:
        self.data = data

    async def __aiter__(self):
        yield self.data


@pytest.mark.anyio
async def test_tool_is_listed() -> None:
    async with Client(server.mcp, raise_exceptions=True) as client:
        result = await client.list_tools()
    names = [tool.name for tool in result.tools]
    assert server.TOOL_NAME in names


@pytest.mark.anyio
@pytest.mark.parametrize(
    ("image_format", "media_type", "extension"),
    [("PNG", "image/png", ".png"), ("JPEG", "image/jpeg", ".jpg")],
)
async def test_valid_raster_persists_atomically(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    image_format: str,
    media_type: str,
    extension: str,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    data = _image_bytes(image_format)

    async def fake_download(_: str) -> server.DownloadedBytes:
        return server.DownloadedBytes(data=data, resolved_url="https://example.org/image", redirects=[])

    monkeypatch.setattr(server, "_download_image", fake_download)
    async with Client(server.mcp, raise_exceptions=True) as client:
        result = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": "https://example.org/image",
                "asset_name": "controlled-fixture",
                "approved_staging_destination": "scriptorium-eval",
                "expected_media_type": media_type,
            },
        )
    payload = result.structured_content
    assert payload["status"] == "success"
    assert payload["actual_media_type"] == media_type
    assert payload["local_relative_path"].endswith(extension)
    saved = root / payload["local_relative_path"]
    assert saved.read_bytes() == data
    assert not list((root / "assets").glob("*.part"))


@pytest.mark.anyio
async def test_non_image_rejected_without_file(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)

    async def fake_download(_: str) -> server.DownloadedBytes:
        return server.DownloadedBytes(data=b"<html>not an image</html>", resolved_url="https://example.org/x", redirects=[])

    monkeypatch.setattr(server, "_download_image", fake_download)
    async with Client(server.mcp, raise_exceptions=True) as client:
        result = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": "https://example.org/x",
                "asset_name": "not-image",
                "approved_staging_destination": "scriptorium-eval",
            },
        )
    assert result.structured_content["failure_category"] == "invalid_image"
    assert not list((root / "assets").iterdir())


def test_declared_expected_type_checks_decoded_content() -> None:
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._validate_image(_image_bytes("PNG"), "image/jpeg")
    assert exc_info.value.category == "unsupported_media_type"


def test_malformed_and_trailing_content_rejected() -> None:
    with pytest.raises(server.AcquisitionFailure):
        server._validate_image(b"\x89PNG\r\n\x1a\nmalformed", None)
    with pytest.raises(server.AcquisitionFailure):
        server._validate_image(_image_bytes("PNG") + b"#!/bin/sh", None)


def test_oversized_dimensions_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(server, "MAX_IMAGE_WIDTH", 8)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._validate_image(_image_bytes("PNG", (16, 4)), None)
    assert exc_info.value.category == "file_too_large"


@pytest.mark.anyio
async def test_internal_and_non_https_sources_rejected() -> None:
    for url in ["http://example.org/a.png", "https://127.0.0.1/a.png", "https://169.254.169.254/a.png"]:
        with pytest.raises(server.AcquisitionFailure) as exc_info:
            await server._validate_public_url(url)
        assert exc_info.value.category == "source_not_permitted"


@pytest.mark.anyio
async def test_internal_redirect_rejected() -> None:
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        await server._validate_public_url("https://127.0.0.1/a.png", redirect=True)
    assert exc_info.value.category == "redirect_rejected"


@pytest.mark.anyio
async def test_pinned_transport_uses_validated_ip_and_original_tls_hostname() -> None:
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))
    backend = RecordingBackend()
    transport = server.PinnedAsyncHTTPTransport(destination, network_backend=backend)
    assert transport.ssl_context.check_hostname is True
    assert transport.ssl_context.verify_mode == ssl.CERT_REQUIRED

    async with httpx.AsyncClient(transport=transport, trust_env=False) as client:
        response = await client.get("https://example.org/image.png")

    assert response.status_code == 200
    assert backend.connections == [("1.1.1.1", 443)]
    assert backend.stream.tls_hostnames == ["example.org"]
    assert any(b"Host: example.org" in write for write in backend.stream.writes)


@pytest.mark.anyio
async def test_destination_change_after_validation_cannot_trigger_second_resolution(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))
    backend = RecordingBackend()

    def forbidden_resolution(*_: object, **__: object) -> object:
        raise AssertionError("The pinned transport must not resolve the hostname again")

    monkeypatch.setattr(socket, "getaddrinfo", forbidden_resolution)
    transport = server.PinnedAsyncHTTPTransport(destination, network_backend=backend)
    async with httpx.AsyncClient(transport=transport, trust_env=False) as client:
        await client.get("https://example.org/rebinding-test")
    assert backend.connections == [("1.1.1.1", 443)]


@pytest.mark.anyio
async def test_mixed_public_and_prohibited_dns_answers_are_rejected(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    answers = [
        (socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", ("1.1.1.1", 443)),
        (socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", ("127.0.0.1", 443)),
    ]
    async def fake_to_thread(function, *args, **kwargs):
        assert function is socket.getaddrinfo
        return answers

    monkeypatch.setattr(server.asyncio, "to_thread", fake_to_thread)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        await server._validate_public_url("https://example.org/image.png")
    assert exc_info.value.category == "source_not_permitted"


@pytest.mark.anyio
async def test_internationalized_hostname_is_normalized_for_transport(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    answers = [(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", ("1.1.1.1", 443))]

    async def fake_to_thread(function, *args, **kwargs):
        assert function is socket.getaddrinfo
        assert args[0] == "xn--bcher-kva.example"
        return answers

    monkeypatch.setattr(server.asyncio, "to_thread", fake_to_thread)
    destination = await server._validate_public_url("https://bücher.example/image.png")
    assert destination.hostname == "xn--bcher-kva.example"


class PeerInfo:
    def __init__(self, address: str) -> None:
        self.address = address

    def get_extra_info(self, info: str) -> object:
        return (self.address, 443) if info == "server_addr" else None


@pytest.mark.anyio
async def test_prohibited_redirect_is_rejected_before_second_transmission(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    requests: list[str] = []

    async def handler(request: httpx.Request) -> httpx.Response:
        requests.append(str(request.url))
        return httpx.Response(
            302,
            headers={"location": "https://127.0.0.1/private.png"},
            extensions={"network_stream": PeerInfo("1.1.1.1")},
        )

    monkeypatch.setattr(server, "_transport_for_destination", lambda _: httpx.MockTransport(handler))
    monkeypatch.setattr(
        server,
        "_validate_public_url",
        lambda url, redirect=False: _redirect_validation(url, redirect),
    )
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        await server._download_image("https://example.org/start")
    assert exc_info.value.category == "redirect_rejected"
    assert requests == ["https://example.org/start"]


async def _redirect_validation(url: str, redirect: bool) -> server.ValidatedDestination:
    if urlsplit(url).hostname == "127.0.0.1":
        raise server.AcquisitionFailure("redirect_rejected", "prohibited redirect")
    return server.ValidatedDestination("example.org", 443, ("1.1.1.1",))


@pytest.mark.anyio
async def test_multiple_redirects_revalidate_and_use_fresh_transports(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    validations: list[str] = []
    transports: list[str] = []
    requests: list[str] = []
    data = _image_bytes("PNG")

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        validations.append(url)
        host = urlsplit(url).hostname or ""
        address = {"a.example": "1.1.1.1", "b.example": "8.8.8.8", "c.example": "9.9.9.9"}[host]
        return server.ValidatedDestination(host, 443, (address,))

    def transport(destination: server.ValidatedDestination) -> httpx.AsyncBaseTransport:
        transports.append(destination.hostname)

        async def handler(request: httpx.Request) -> httpx.Response:
            requests.append(str(request.url))
            if destination.hostname == "a.example":
                return httpx.Response(302, headers={"location": "https://b.example/two"}, extensions={"network_stream": PeerInfo("1.1.1.1")})
            if destination.hostname == "b.example":
                return httpx.Response(307, headers={"location": "https://c.example/final.png"}, extensions={"network_stream": PeerInfo("8.8.8.8")})
            return httpx.Response(200, stream=BytesBody(data), extensions={"network_stream": PeerInfo("9.9.9.9")})

        return httpx.MockTransport(handler)

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(server, "_transport_for_destination", transport)
    result = await server._download_image("https://a.example/one")
    assert result.data == data
    assert validations == requests
    assert transports == ["a.example", "b.example", "c.example"]


@pytest.mark.anyio
async def test_same_host_redirect_still_uses_fresh_pinned_transport(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    validations = 0
    transports = 0
    data = _image_bytes("PNG")

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        nonlocal validations
        validations += 1
        return server.ValidatedDestination("same.example", 443, ("1.1.1.1",))

    def transport(destination: server.ValidatedDestination) -> httpx.AsyncBaseTransport:
        nonlocal transports
        transports += 1

        async def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path == "/start":
                return httpx.Response(302, headers={"location": "/final.png"}, extensions={"network_stream": PeerInfo("1.1.1.1")})
            return httpx.Response(200, stream=BytesBody(data), extensions={"network_stream": PeerInfo("1.1.1.1")})

        return httpx.MockTransport(handler)

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(server, "_transport_for_destination", transport)
    result = await server._download_image("https://same.example/start")
    assert result.data == data
    assert validations == 2
    assert transports == 2


@pytest.mark.anyio
@pytest.mark.parametrize("certificate_case", ["hostname mismatch", "untrusted certificate"])
async def test_tls_verification_failure_rejects_download(
    monkeypatch: pytest.MonkeyPatch,
    certificate_case: str,
) -> None:
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))
    stream = RecordingStream(tls_error=httpcore.ConnectError(certificate_case))
    backend = RecordingBackend(stream)

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        return destination

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(
        server,
        "_transport_for_destination",
        lambda resolved: server.PinnedAsyncHTTPTransport(resolved, network_backend=backend),
    )
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        await server._download_image("https://example.org/image.png")
    assert exc_info.value.category == "source_not_permitted"
    assert exc_info.value.retryable is False
    assert stream.tls_hostnames == ["example.org"]


@pytest.mark.anyio
async def test_pinned_connect_timeout_is_structured(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        return destination

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(
        server,
        "_transport_for_destination",
        lambda resolved: server.PinnedAsyncHTTPTransport(resolved, network_backend=TimeoutBackend()),
    )
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        await server._download_image("https://example.org/image.png")
    assert exc_info.value.category == "timeout"
    assert exc_info.value.retryable is True


@pytest.mark.anyio
async def test_interrupted_transfer_leaves_no_completed_artifact(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        return destination

    async def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            stream=InterruptedBody(),
            extensions={"network_stream": PeerInfo("1.1.1.1")},
        )

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(server, "_transport_for_destination", lambda _: httpx.MockTransport(handler))
    async with Client(server.mcp, raise_exceptions=True) as client:
        result = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": "https://example.org/image.png",
                "asset_name": "interrupted-transfer",
                "approved_staging_destination": "scriptorium-eval",
            },
        )
    assert result.structured_content["status"] == "failure"
    assert result.structured_content["failure_category"] == "network_unavailable"
    assert not list((root / "assets").iterdir())


def test_peer_must_match_frozen_validated_set() -> None:
    response = httpx.Response(200, extensions={"network_stream": PeerInfo("8.8.8.8")})
    destination = server.ValidatedDestination("example.org", 443, ("1.1.1.1",))
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._validate_connected_peer(response, destination)
    assert exc_info.value.category == "source_not_permitted"


@pytest.mark.anyio
async def test_resource_governor_rate_transfer_pixel_and_duplicate_limits(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    governor = server.ResourceGovernor()
    monkeypatch.setattr(server, "MAX_REQUESTS_PER_WINDOW", 2)
    await governor.admit_request()
    await governor.admit_request()
    with pytest.raises(server.AcquisitionFailure):
        await governor.admit_request()

    governor = server.ResourceGovernor()
    monkeypatch.setattr(server, "MAX_PROCESS_DOWNLOAD_BYTES", 3)
    await governor.charge_download_bytes(2)
    with pytest.raises(server.AcquisitionFailure):
        await governor.charge_download_bytes(2)
    with pytest.raises(server.AcquisitionFailure):
        await governor.charge_download_bytes(1)

    governor = server.ResourceGovernor()
    monkeypatch.setattr(server, "MAX_IDENTICAL_DOWNLOADS", 1)
    await governor.record_content_identity(b"same")
    with pytest.raises(server.AcquisitionFailure):
        await governor.record_content_identity(b"same")

    governor = server.ResourceGovernor()
    monkeypatch.setattr(server, "MAX_PROCESS_DECODED_PIXELS", 10)
    image = server.ValidatedImage(b"x", "image/png", ".png", 4, 2)
    await governor.record_decoded_image(image)
    with pytest.raises(server.AcquisitionFailure):
        await governor.record_decoded_image(image)
    assert governor._decoded_pixels == 16


@pytest.mark.anyio
async def test_resource_governor_limits_concurrency(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(server, "MAX_CONCURRENT_REQUESTS", 2)
    governor = server.ResourceGovernor()
    active = 0
    maximum = 0

    async def worker() -> None:
        nonlocal active, maximum
        async with governor.slot():
            active += 1
            maximum = max(maximum, active)
            await asyncio.sleep(0)
            active -= 1

    await asyncio.gather(*(worker() for _ in range(6)))
    assert maximum == 2


def test_persistent_staging_quota_is_enforced(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    monkeypatch.setattr(server, "MAX_STAGING_BYTES", len(image.data) - 1)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "over-quota", image)
    assert exc_info.value.category == "resource_limit"
    assert not list((root / "assets").iterdir())


def test_orphaned_partial_files_count_toward_staging_quota(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    (root / "assets" / ".orphan.part").write_bytes(b"x" * len(image.data))
    monkeypatch.setattr(server, "MAX_STAGING_BYTES", len(image.data))
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "blocked-by-orphan", image)
    assert exc_info.value.category == "resource_limit"
    assert [path.name for path in (root / "assets").iterdir()] == [".orphan.part"]


def test_post_link_sync_failure_removes_final_and_temporary_files(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    real_fsync = server.os.fsync
    calls = 0

    def fail_directory_sync(fd: int) -> None:
        nonlocal calls
        calls += 1
        if calls == 2:
            raise OSError("controlled directory sync failure")
        real_fsync(fd)

    monkeypatch.setattr(server.os, "fsync", fail_directory_sync)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "sync-failure", image)
    assert exc_info.value.category == "storage_failure"
    assert not list((root / "assets").iterdir())


def test_unauthorized_destination_rejected(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv(server.DESTINATIONS_ENV, json.dumps({"scriptorium-eval": str(tmp_path)}))
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._load_destination("not-approved")
    assert exc_info.value.category == "destination_not_permitted"


def test_path_traversal_and_symlink_escape_rejected(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "../escape", image)
    assert exc_info.value.category == "destination_not_permitted"

    outside = tmp_path / "outside"
    outside.mkdir()
    (root / "assets").rmdir()
    (root / "assets").symlink_to(outside, target_is_directory=True)
    with pytest.raises(server.AcquisitionFailure):
        server._persist_atomic(root, "safe-name", image)
    assert not list(outside.iterdir())


def test_collision_does_not_overwrite(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    tokens = iter(["11111111", "11111111", "22222222"])
    monkeypatch.setattr(server.secrets, "token_hex", lambda _: next(tokens))
    first = server._persist_atomic(root, "collision", image)
    second = server._persist_atomic(root, "collision", image)
    assert first != second
    assert (root / first).read_bytes() == image.data
    assert (root / second).read_bytes() == image.data


def test_interrupted_write_leaves_no_completed_file(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)

    def fail_write(_: int, __: bytes) -> None:
        raise OSError("simulated interruption")

    monkeypatch.setattr(server, "_write_all", fail_write)
    with pytest.raises(server.AcquisitionFailure):
        server._persist_atomic(root, "interrupted", image)
    assert not list((root / "assets").iterdir())


@pytest.mark.anyio
async def test_timeout_is_structured(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)

    async def fake_download(_: str) -> server.DownloadedBytes:
        raise server.AcquisitionFailure("timeout", "The image request timed out.", retryable=True)

    monkeypatch.setattr(server, "_download_image", fake_download)
    async with Client(server.mcp, raise_exceptions=True) as client:
        result = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": "https://example.org/x.png",
                "asset_name": "timeout-case",
                "approved_staging_destination": "scriptorium-eval",
            },
        )
    assert result.structured_content == {
        "status": "failure",
        "resolved_source_url": None,
        "source_page_url": None,
        "local_relative_path": None,
        "actual_media_type": None,
        "size_bytes": None,
        "content_hash": None,
        "image_width": None,
        "image_height": None,
        "license_metadata": None,
        "creator_metadata": None,
        "redirect_information": None,
        "failure_category": "timeout",
        "safe_error_message": "The image request timed out.",
        "retryable": True,
    }


def test_persist_atomic_temp_collision_preserves_existing_part_and_succeeds(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    existing_part = root / "assets" / ".asset-aaaa1111.part"
    existing_part.write_bytes(b"preexisting-part")
    unrelated = root / "assets" / "keep.png"
    unrelated.write_bytes(b"keep")
    tokens = iter(["aaaa1111", "bbbb2222"])
    monkeypatch.setattr(server.secrets, "token_hex", lambda _: next(tokens))

    rel = server._persist_atomic(root, "asset", image)
    assert rel == "assets/asset-bbbb2222.png"
    assert existing_part.read_bytes() == b"preexisting-part"
    assert unrelated.read_bytes() == b"keep"


def test_persist_atomic_all_temp_collisions_preserve_existing_files(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    existing_part = root / "assets" / ".asset-deadbeef.part"
    existing_part.write_bytes(b"do-not-delete")
    monkeypatch.setattr(server.secrets, "token_hex", lambda _: "deadbeef")

    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "asset", image)
    assert exc_info.value.category == "storage_failure"
    assert existing_part.read_bytes() == b"do-not-delete"


def test_persist_atomic_open_failure_before_ownership_preserves_existing_files(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    existing_part = root / "assets" / ".asset-cafe1234.part"
    existing_part.write_bytes(b"owned-elsewhere")
    monkeypatch.setattr(server.secrets, "token_hex", lambda _: "cafe1234")
    real_open = server.os.open

    def fail_temp_open(path, flags, *args, **kwargs):
        if isinstance(path, str) and path.endswith(".part"):
            raise PermissionError("simulated open failure")
        return real_open(path, flags, *args, **kwargs)

    monkeypatch.setattr(server.os, "open", fail_temp_open)
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._persist_atomic(root, "asset", image)
    assert exc_info.value.category == "storage_failure"
    assert existing_part.read_bytes() == b"owned-elsewhere"


def test_persist_atomic_final_collision_cleans_owned_temp_and_preserves_existing_final(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "stage"
    _configure_destination(monkeypatch, root)
    image = server._validate_image(_image_bytes("PNG"), None)
    existing_final = root / "assets" / "asset-11111111.png"
    existing_final.write_bytes(b"existing-final")
    tokens = iter(["11111111", "22222222"])
    monkeypatch.setattr(server.secrets, "token_hex", lambda _: next(tokens))

    rel = server._persist_atomic(root, "asset", image)
    assert rel == "assets/asset-22222222.png"
    assert existing_final.read_bytes() == b"existing-final"
    assert not (root / "assets" / ".asset-11111111.part").exists()
    assert not (root / "assets" / ".asset-22222222.part").exists()


def test_minimum_dimensions_rejected_when_configured(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRIPTORIUM_IMAGE_MIN_WIDTH", "400")
    monkeypatch.setenv("SCRIPTORIUM_IMAGE_MIN_HEIGHT", "250")
    with pytest.raises(server.AcquisitionFailure) as exc_info:
        server._validate_image(_image_bytes("PNG", (32, 24)), None)
    assert exc_info.value.category == "invalid_image"

    valid = server._validate_image(_image_bytes("PNG", (400, 250)), None)
    assert (valid.width, valid.height) == (400, 250)


@pytest.mark.anyio
async def test_download_requests_identity_accept_encoding(monkeypatch: pytest.MonkeyPatch) -> None:
    seen_headers: list[dict[str, str]] = []
    data = _image_bytes("PNG")

    async def validate(url: str, redirect: bool = False) -> server.ValidatedDestination:
        return server.ValidatedDestination("example.org", 443, ("1.1.1.1",))

    def transport(_: server.ValidatedDestination) -> httpx.AsyncBaseTransport:
        async def handler(request: httpx.Request) -> httpx.Response:
            seen_headers.append(dict(request.headers))
            return httpx.Response(200, stream=BytesBody(data), extensions={"network_stream": PeerInfo("1.1.1.1")})

        return httpx.MockTransport(handler)

    monkeypatch.setattr(server, "_validate_public_url", validate)
    monkeypatch.setattr(server, "_transport_for_destination", transport)
    await server._download_image("https://example.org/image.png")
    assert seen_headers[0]["accept-encoding"] == "identity"


@pytest.mark.anyio
async def test_custom_allowlisted_destination_accepted_and_sha256_deduped(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    root = tmp_path / "custom"
    (root / "assets").mkdir(parents=True)
    monkeypatch.setenv(server.DESTINATIONS_ENV, json.dumps({"vault-custom": str(root)}))
    data = _image_bytes("PNG")

    async def fake_download(_: str) -> server.DownloadedBytes:
        return server.DownloadedBytes(data=data, resolved_url="https://example.org/diagram.png", redirects=[])

    monkeypatch.setattr(server, "_download_image", fake_download)
    async with Client(server.mcp, raise_exceptions=True) as client:
        paths = []
        for idx in range(3):
            res = await client.call_tool(
                server.TOOL_NAME,
                {
                    "source_url": "https://example.org/diagram.png",
                    "asset_name": f"diagram-{idx}",
                    "approved_staging_destination": "vault-custom",
                },
            )
            assert res.structured_content["status"] == "success"
            paths.append(res.structured_content["local_relative_path"])
        rejected = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": "https://example.org/diagram.png",
                "asset_name": "diagram-bad",
                "approved_staging_destination": "unapproved-dest",
            },
        )
        assert rejected.structured_content["failure_category"] == "destination_not_permitted"

    assert len(set(paths)) == 1
    assert len(list((root / "assets").iterdir())) == 1
