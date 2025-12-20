import asyncio
from loguru import logger
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from helpers.config import get_settings, Settings
from pydantic import SecretStr

app_settings : Settings = get_settings()

model = ChatOllama(
    model="qwen3-coder:480b-cloud",
    base_url=app_settings.OLLAMA_CLOUD_BASE_API,
    client_kwargs={"headers": {"Authorization": "Bearer " + app_settings.OLLAMA_CLOUD_ACCESS_TOKEN}},
)

server_params = StdioServerParameters(
    command="python",
    args=["/home/ayaha/code/mcp-101/src/math_server.py"]
)


async def run_agent():
    async with stdio_client(server_params) as (read, write):
        logger.info(read)
        logger.info(write)
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            logger.info(tools)
            agent = create_agent(model, tools)
            response = await agent.ainvoke({"messages": "What's (3+5) x 12 ?"})
            logger.info(response)
            

if __name__ == "__main__":
    asyncio.run(run_agent())