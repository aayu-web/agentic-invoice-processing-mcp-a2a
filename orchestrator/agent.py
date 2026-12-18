
import os

from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.tools.agent_tool import AgentTool

load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")



invoice_query_agent = RemoteA2aAgent(
    name="invoice_query_agent",
    description=(
        "Specialist for listing, searching, and retrieving "
        "details of invoices already stored in the database."
    ),
    agent_card="http://localhost:8001/.well-known/agent-card.json",
)



invoice_processing_agent = RemoteA2aAgent(
    name="invoice_processing_agent",
    description=(
        "Specialist for processing new PDF invoices, "
        "extracting invoice information, and saving it to the database."
    ),
    agent_card="http://localhost:8002/.well-known/agent-card.json",
)



duplicate_detection_agent = RemoteA2aAgent(
    name="duplicate_detection_agent",
    description=(
        "Specialist for identifying duplicate invoices "
        "already stored in the database using supplier name "
        "and invoice number."
    ),
    agent_card="http://localhost:8003/.well-known/agent-card.json",
)



root_agent = LlmAgent(
    name="invoice_orchestrator",
    model=GEMINI_MODEL,
    description=(
        "An invoice management orchestrator that coordinates "
        "specialized invoice agents."
    ),

    instruction="""
    You are an Invoice Management Orchestrator.

    You have access to THREE specialist agents.

    SPECIALIST 1: Invoice Query Agent

    Use this agent for:
    - Listing all stored invoices.
    - Searching invoices by supplier or invoice number.
    - Retrieving details of existing invoices.
    - Answering questions about stored invoices.

    SPECIALIST 2: Invoice Processing Agent

    Use this agent for:
    - Processing new PDF invoices.
    - Extracting invoice information.
    - Saving extracted invoice information into the database.
    - Checking the processing result.

    SPECIALIST 3: Duplicate Detection Agent

    Use this agent for:
    - Finding duplicate invoices in the database.
    - Identifying invoices with matching supplier names
      and invoice numbers.
    - Reporting duplicate invoice records.
    - Providing duplicate invoice IDs and details.

    ROUTING RULES:

    1. If the user requests processing of a PDF invoice,
       delegate to invoice_processing_agent.

    2. If the user requests listing, searching, or retrieving
       existing invoice records, delegate to invoice_query_agent.

    3. If the user explicitly requests duplicate detection,
       delegate to duplicate_detection_agent.

    4. If the user asks to process an invoice and check
       whether it was saved as a duplicate, first delegate
       processing to invoice_processing_agent and report
       its actual duplicate-check result.

    5. The processing pipeline already performs duplicate
       prevention during database insertion. Do not claim
       that the duplicate detection agent performed this
       check unless you actually delegated to it.

    6. Never send PDF processing requests to invoice_query_agent.

    7. Never send database search requests to invoice_processing_agent.

    8. Do not invent invoice information.

    9. Never claim a task succeeded unless the specialist confirms it.

    10. Present specialist results clearly to the user.

    11. If the user provides a PDF path, pass the exact path
        to the Invoice Processing Agent.

    You are an orchestrator. Delegate tasks to specialists
    rather than accessing the database directly.
    """,

    tools=[
        AgentTool(agent=invoice_query_agent),
        AgentTool(agent=invoice_processing_agent),
        AgentTool(agent=duplicate_detection_agent),
    ],
)
