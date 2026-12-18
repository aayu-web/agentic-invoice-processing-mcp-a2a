
import asyncio
import os

from dotenv import load_dotenv
from google import genai
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=GEMINI_API_KEY)

server_params = StdioServerParameters(
    command="uv",
    args=["run", "python", "-m", "src.mcp_server"],
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nConnected MCP tools:")
            for tool in tools.tools:
                print(f"- {tool.name}")

            # DEBUG: Test MCP tool directly
            print("\nDEBUG: Testing list_invoices directly...")

            try:
                result = await asyncio.wait_for(
                    session.call_tool("list_invoices", {}),
                    timeout=20
                )

                print("\nDEBUG: MCP tool executed successfully!")
                print("Result:", result)

            except asyncio.TimeoutError:
                print("\nDEBUG: list_invoices timed out after 20 seconds")

            except Exception as e:
                print("\nDEBUG: MCP tool failed:", repr(e))

            # Create Gemini chat
            chat = client.aio.chats.create(
                model=GEMINI_MODEL,
                config=genai.types.GenerateContentConfig(
                    tools=[session],
                    temperature=0,
                    system_instruction=(
                        "You are an AI invoice processing assistant. "
                        "Use available MCP tools to answer questions about invoices. "
                        "Use process_invoice_tool to process PDF invoices. "
                        "Never claim an invoice was processed unless the tool confirms it. "
                        "Explain when an invoice is detected as a duplicate. "
                        "Never invent invoice information."
                    )
                )
            )

            print("\nInvoice AI Agent is ready!")
            print("\nAsk questions about your invoices.")
            print("Type 'exit' to quit.\n")

            while True:

                user_input = input("You: ").strip()

                if user_input.lower() in ["exit", "quit"]:
                    break

                if not user_input:
                    continue

                try:
                    response = await chat.send_message(user_input)

                    print("\nGemini:", response.text or "No text response.")

                except Exception as e:
                    print(f"\nError: {e}")

                print()


if __name__ == "__main__":
    asyncio.run(main())
