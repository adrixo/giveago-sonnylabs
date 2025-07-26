import asyncio
from fastmcp import MCPClient

async def call_tool(name: str):
    async with MCPClient("http://localhost:8000") as client:
        result = await client.call_tool("add", {"a": 5, "b": 7})
        print(result)

asyncio.run(call_tool("add"))