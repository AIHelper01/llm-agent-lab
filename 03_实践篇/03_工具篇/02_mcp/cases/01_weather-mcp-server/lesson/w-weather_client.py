"""Run with the project Python after starting the Docker service."""
import asyncio
import json
from contextlib import asynccontextmanager

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

url = "http://127.0.0.1:16686/mcp"


@asynccontextmanager
async def connect():
    async with streamable_http_client(url) as (rx, tx, _):
        async with ClientSession(rx, tx) as session:
            await session.initialize()
            yield session


async def show_tools(session):
    page = await session.list_tools()
    for tool in page.tools:
        print(tool.name, tool.inputSchema["required"])
    assert {tool.name for tool in page.tools} == {"get_weather", "get_forecast"}


async def call(session, name, location):
    result = await session.call_tool(name, {"location": location})
    if result.isError:
        raise RuntimeError(result.content[0].text)
    return json.loads(result.content[0].text)


async def main():
    async with connect() as session:
        await show_tools(session)
        now = await call(session, "get_weather", "Beijing")
        print(now["city"], now["current"])
        outlook = await call(session, "get_forecast", "Beijing")
        for row in outlook["forecast"]:
            print(row["utc"], row["temp_c"], row["sky"])


if __name__ == "__main__":
    asyncio.run(main())
