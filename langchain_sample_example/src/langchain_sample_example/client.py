import asyncio
import os
from typing import Any

from langchain_core.messages import HumanMessage, ToolMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def _main() -> None:
    api_key = os.environ.get("OPENAI_API_KEY", "lm-studio")
    base_url = os.environ.get("OPENAI_BASE_URL", "http://127.0.0.1:1234/v1")
    model_name = os.environ.get("OPENAI_MODEL", "qwen/qwen3.5-9b")

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "--directory", "../sample_example", "sample-example"],
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)

            llm = ChatOpenAI(
                model=model_name,
                api_key=api_key,
                base_url=base_url,
                temperature=0,
            )
            llm_with_tools = llm.bind_tools(tools)

            messages: list[Any] = [
                HumanMessage(content="Use available tools to greet Sridevi.")
            ]

            first_response = await llm_with_tools.ainvoke(messages)
            messages.append(first_response)

            if not first_response.tool_calls:
                print(first_response.content)
                return

            tools_by_name = {tool.name: tool for tool in tools}
            for tool_call in first_response.tool_calls:
                tool = tools_by_name[tool_call["name"]]
                tool_result = await tool.ainvoke(tool_call["args"])
                messages.append(
                    ToolMessage(
                        content=str(tool_result),
                        tool_call_id=tool_call["id"],
                    )
                )

            final_response = await llm_with_tools.ainvoke(messages)
            print(final_response.content)


def run() -> None:
    asyncio.run(_main())


if __name__ == "__main__":
    run()
