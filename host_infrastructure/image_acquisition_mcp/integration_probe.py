from __future__ import annotations

import anyio
import os
from mcp import Client

import server


SOURCE_URL = os.environ.get(
    "SCRIPTORIUM_PROBE_SOURCE_URL",
    "https://upload.wikimedia.org/wikipedia/commons/c/c7/Pendulum.PNG",
)
SOURCE_PAGE_URL = os.environ.get(
    "SCRIPTORIUM_PROBE_SOURCE_PAGE_URL",
    "https://commons.wikimedia.org/wiki/File:Pendulum.PNG",
)
ASSET_NAME = os.environ.get("SCRIPTORIUM_PROBE_ASSET_NAME", "pendulum-integration-probe")
EXPECTED_MEDIA_TYPE = os.environ.get("SCRIPTORIUM_PROBE_EXPECTED_MEDIA_TYPE", "image/png")


async def main() -> None:
    async with Client(server.mcp, raise_exceptions=True) as client:
        listed = await client.list_tools()
        names = [tool.name for tool in listed.tools]
        if server.TOOL_NAME not in names:
            raise RuntimeError(f"Missing tool: {server.TOOL_NAME}")
        result = await client.call_tool(
            server.TOOL_NAME,
            {
                "source_url": SOURCE_URL,
                "asset_name": ASSET_NAME,
                "approved_staging_destination": "scriptorium-eval",
                "source_page_url": SOURCE_PAGE_URL,
                "expected_media_type": EXPECTED_MEDIA_TYPE,
            },
        )
        print(result.model_dump_json(indent=2, exclude_none=True))
        if result.structured_content.get("status") != "success":
            raise RuntimeError("Integration acquisition failed")


if __name__ == "__main__":
    anyio.run(main)
