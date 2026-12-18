
from pathlib import Path
from src.database import find_duplicate_invoices
from mcp.server.fastmcp import FastMCP

from src.database import (
    get_all_invoices,
    get_invoice_by_id,
    search_invoices
)

from src.process_invoice import process_invoice as run_invoice_pipeline


mcp = FastMCP("Invoices MCP Server")


@mcp.tool()
def process_invoice_tool(invoice_path: str) -> dict:
    """Extract invoice information from a PDF and save it to SQL."""

    path = Path(invoice_path)

    if not path.exists():
        raise FileNotFoundError(f"Invoice file not found: {invoice_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF invoices are supported.")

    return run_invoice_pipeline(str(path.resolve()))


@mcp.tool()
def list_invoices() -> list[dict]:
    """Retrieve all invoices stored in the SQL database."""

    return get_all_invoices()


@mcp.tool()
def get_invoice(invoice_id: int) -> dict:
    """Retrieve an invoice using its database ID."""

    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        return {"error": f"Invoice with ID {invoice_id} not found"}

    return invoice


@mcp.tool()
def search_invoice(
    supplier_name: str = "",
    invoice_number: str = ""
) -> list[dict]:
    """Search invoices by supplier name or invoice number."""

    if not supplier_name and not invoice_number:
        return []

    return search_invoices(supplier_name, invoice_number)



@mcp.tool()
def find_duplicate_invoices_tool() -> list[dict]:
    """Find invoices with the matching supplier names and invoices number"""
    return find_duplicate_invoices()


if __name__ == "__main__":
    mcp.run(transport="stdio")
