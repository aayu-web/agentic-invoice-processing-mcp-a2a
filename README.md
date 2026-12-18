\# Agentic Invoice Processing System using MCP and A2A



An AI-powered invoice management system built using \*\*Google Gemini, Model Context Protocol (MCP), Agent-to-Agent (A2A) communication, Google ADK, and SQLite\*\*.



The project demonstrates how multiple specialized AI agents can collaborate to process PDF invoices, retrieve stored invoice information, and detect duplicate records through a centralized orchestrator.



\## Architecture



The system consists of three specialized agents coordinated by an orchestrator.



\### 1. Invoice Processing Agent

\- Processes PDF invoices.

\- Extracts invoice information using Gemini.

\- Saves extracted information into SQLite through MCP tools.

\- Checks for duplicate invoices before insertion.



\### 2. Invoice Query Agent

\- Retrieves all stored invoices.

\- Searches invoices by supplier name or invoice number.

\- Retrieves invoice details using database IDs.

\- Answers questions using database records.



\### 3. Duplicate Detection Agent

\- Identifies duplicate invoice records.

\- Compares normalized supplier names and invoice numbers.

\- Reports matching invoice records without modifying the database.



\### 4. Invoice Orchestrator

\- Coordinates the three specialized agents.

\- Uses A2A communication to delegate tasks.

\- Routes user requests to the appropriate agent.

\- Combines specialist results into responses.



\## Technologies Used



\- Python

\- Google Gemini

\- Google Agent Development Kit (ADK)

\- Model Context Protocol (MCP)

\- Agent-to-Agent (A2A) Protocol

\- SQLite

\- PyPDF2

\- Uvicorn

\- uv



\## MCP Tools



The MCP server exposes the following tools:



| Tool | Description |

|---|---|

| `process\_invoice\_tool` | Processes PDF invoices and stores extracted information |

| `list\_invoices` | Retrieves all stored invoices |

| `get\_invoice` | Retrieves an invoice using its database ID |

| `search\_invoice` | Searches by supplier name or invoice number |

| `find\_duplicate\_invoices\_tool` | Identifies duplicate invoice records |



\## Project Structure



```text

Mcp-server/

│

├── agents/

│

├── invoices/

│

├── orchestrator/

│   └── agent.py

│

├── src/

│   ├── agents/

│   │   ├── invoice\_processing\_agent.py

│   │   ├── invoice\_query\_agent.py

│   │   └── duplicate\_agent.py

│   │

│   ├── mcp\_utils/

│   ├── database.py

│   ├── gemini\_mcp\_agent.py

│   ├── invoice\_extractor.py

│   ├── mcp\_server.py

│   ├── pdf\_extractor.py

│   └── process\_invoice.py

│

├── .env.example

├── .gitignore

├── pyproject.toml

├── uv.lock

└── README.md

```



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/aayu-web/agentic-invoice-processing-mcp-a2a.git

cd agentic-invoice-processing-mcp-a2a

```



\### 2. Install dependencies



Install \[uv](https://docs.astral.sh/uv/) if it is not already installed.



```bash

uv sync

```



\### 3. Configure environment variables



Create a `.env` file in the project root:



```env

GOOGLE\_API\_KEY=your\_google\_api\_key

GEMINI\_MODEL=gemini-3.6-flash

```



Replace the API key with your own Google Gemini API key.



\## Running the Project



Start each specialist agent in a separate terminal from the project root.



\### Terminal 1 — Invoice Query Agent



```bash

uv run python -m src.agents.invoice\_query\_agent

```



Runs on port `8001`.



\### Terminal 2 — Invoice Processing Agent



```bash

uv run python -m src.agents.invoice\_processing\_agent

```



Runs on port `8002`.



\### Terminal 3 — Duplicate Detection Agent



```bash

uv run python -m src.agents.duplicate\_agent

```



Runs on port `8003`.



\### Terminal 4 — Invoice Orchestrator



```bash

uv run adk run orchestrator

```



The orchestrator connects to the three specialist agents through their A2A agent cards.



\## Example Tasks



The system supports requests such as:



\- Process a new PDF invoice.

\- List all stored invoices.

\- Search invoices by supplier name.

\- Retrieve an invoice using its database ID.

\- Find duplicate invoices.

\- Ask questions about stored invoice records.



\## Key Concepts Demonstrated



\- Building an MCP server and exposing custom tools.

\- Connecting Gemini agents to MCP tools.

\- Creating specialized agents using Google ADK.

\- Implementing A2A communication between independent agents.

\- Building a centralized multi-agent orchestrator.

\- Extracting structured information from PDF documents.

\- Managing invoice records using SQLite.

\- Implementing duplicate prevention and detection.



\## Learning Journey



This project evolved through three stages:



1\. \*\*Direct tool integration:\*\* Connecting an LLM with custom Python functions.

2\. \*\*MCP integration:\*\* Exposing application functionality through a standardized MCP server.

3\. \*\*A2A architecture:\*\* Creating specialized agents that communicate with each other through A2A and coordinate using an orchestrator.



This is a hands-on learning project exploring MCP and multi-agent AI systems.

