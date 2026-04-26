import asyncio

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def _main() -> None:
    server_params = StdioServerParameters(
        command="uv",
        args=["run", "sample-example"],
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool("greet", {"name": "Sridevi"})
            print(result)


def run() -> None:
    asyncio.run(_main())


if __name__ == "__main__":
    run()
