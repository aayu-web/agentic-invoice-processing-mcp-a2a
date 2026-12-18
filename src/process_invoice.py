
from src.pdf_extractor import extract_text_from_pdf
from src.invoice_extractor import extract_invoice_fields
from src.database import initialize_database, save_invoice


def process_invoice(invoice_path: str):
    initialize_database()

    invoice_text = extract_text_from_pdf(invoice_path)

    invoice_data = extract_invoice_fields(invoice_text)

    invoice_id = save_invoice(invoice_data, invoice_path)

    return {
        "invoice_id": invoice_id,
        "invoice_data": invoice_data
    }
