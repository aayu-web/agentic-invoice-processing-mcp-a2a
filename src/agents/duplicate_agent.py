import os
import uvicorn

from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams

from mcp import StdioServerParameters
from google.adk.a2a.utils.agent_to_a2a import to_a2a

load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL","gemini-3.6-flash")

duplicate_mcp_toolset = McpToolset(
    connection_params = StdioConnectionParams(
        server_params = StdioServerParameters(
            command = "uv",
            args=["run","python","-m","src.mcp_server"]

        ),
        timeout = 60
    ),
    tool_filter = ["find_duplicate_invoices_tool"],
)


root_agent = LlmAgent(
    name="duplicate_detection_agent",
    model = GEMINI_MODEL,
    description=(
        "specialist agent for identifying duplicate invoices " 
        "stored in the invoice database"
    ),
    instruction="""
You are a duplicate invoice detection specialist 
your responsibility is to identify duplicate invoices using the find_duplicate_invoices_tool 
Follow these rules:
1.When asked to find or list duplicate invoices , 
invoke find_duplicate_invoices_tool

2. report the matching invoice records clearly 
3. explain why records are considered duplicates 
4. show invoices IDS , supplier names , invoice number , amount and surce files whenever available 
5 if no duplicate is found , explicitly report that 
6 . Never delete or modify invoice records 
7 . Never invent invoices information 
8 . only report results returned by mcp tool

""",
   tools = [duplicate_mcp_toolset],
)


a2a_app = to_a2a(
    root_agent , 
    host="localhost",
    port=8003,
)


if __name__=="__main__":
    print("Starting duplicate detection agent on port 8003...")

    uvicorn.run(
        a2a_app,
        host="127.0.0.1",
        port = 8003,
    )