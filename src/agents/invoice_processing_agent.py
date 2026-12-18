import os
import uvicorn

from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams

from mcp import StdioServerParameters


load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")



invoice_mcp_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uv",
            args=["run", "python", "-m", "src.mcp_server"],
        ),
        timeout=60,
    ),
    tool_filter=["process_invoice_tool"],
)



root_agent = LlmAgent(
    name="invoice_processing_agent",
    model=GEMINI_MODEL,
    description=(
        "A specialist agent that processes PDF invoices, "
        "extracts invoice information and saves it to the database."
    ),
    instruction="""
    You are an Invoice Processing Specialist.

    Your responsibility is to process PDF invoices using
    the process_invoice_tool available through MCP.

    Follow these rules:

    1. When the user provides a PDF invoice path,
       invoke process_invoice_tool with that path.

    2. Never claim an invoice was processed unless
       the MCP tool confirms successful execution.

    3. Carefully inspect the tool result.

    4. If the tool reports that the invoice is a duplicate,
       clearly tell the user that it already exists.

    5. If processing succeeds, summarize the extracted
       invoice information returned by the tool.

    6. Never invent supplier names, invoice numbers,
       amounts or other invoice details.

    7. If the PDF path is missing, ask the user to provide it.

    You are responsible for PDF processing, not general
    invoice database searches.
    """,
    tools=[invoice_mcp_toolset],
)



a2a_app = to_a2a(
    root_agent,
    host="localhost",
    port=8002,
)


if __name__ == "__main__":
    print("Starting Invoice Processing Agent on port 8002...")

    uvicorn.run(
        a2a_app,
        host="127.0.0.1",
        port=8002,
    )