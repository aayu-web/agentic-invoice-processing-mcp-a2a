import os 
import uvicorn

from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams

from mcp import StdioServerParameters

load_dotenv()

GEMINI_MODEL =os.getenv("GEMINI_MODEL","gemini-3.6-flash")

invoice_mcp_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uv",
            args=["run", "python", "-m", "src.mcp_server"],
        ),
        timeout=20,
    ),
    tool_filter=[
        "list_invoices",
        "get_invoice",
        "search_invoice",
    ],
)

root_agent = LlmAgent(
    name = "invoice_query_agent",
    model = GEMINI_MODEL,
    description=(
        "A specialist agent that retrives and answers question about the stored invoices"
    ),
    instruction="""
You are an Invoice Query Specialist.
your core responsibility are :
1.Retrive all the stores invoices
2. search invoices by supplier name 
3. retrieve invoice details using database ID
4. answer questions using the information returned by the mcp tools
Rule:
-always use mcp tools for onvoice database infromation
-never invent invoice details 
- never clain an invoice exists unless the database confirms it 
-clearly distinguish databse record the database confirms it 
-when asked to calculate totals , explain what records 
were included in the calculation 
- you cannot process new pdf invoices
""",
    tools=[invoice_mcp_toolset],

)

a2a_app = to_a2a(
    root_agent,
    host="localhost",
    port=8001,
)
if __name__=="__main__":
    print("Starting invoice query agent on port 8001...")
    uvicorn.run(
        a2a_app,
        host="127.0.0.1",
        port=8001,
    )