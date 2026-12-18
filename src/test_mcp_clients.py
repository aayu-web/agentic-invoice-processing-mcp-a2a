
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    command="uv",
    args=["run", "python", "-m", "src.mcp_server"],
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nAvailable MCP tools:")

            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            result = await session.call_tool("list_invoices", {})

            print("\nStored invoices:")
            for invoice in result.content:
                print(invoice.text)

            search_result = await session.call_tool(
                "search_invoice",
                {"supplier_name": "Contoso"}
            )

            print("\nSearch results:")
            for invoice in search_result.content:
                print(invoice.text)


if __name__ == "__main__":
    asyncio.run(main())
