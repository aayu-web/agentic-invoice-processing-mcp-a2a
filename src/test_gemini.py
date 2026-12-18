
import os

from src.pdf_extractor import extract_text_from_pdf
from src.invoice_extractor import extract_invoice_fields

invoice_path = "invoices/demo-invoice-20tax-2.pdf"

invoice_text = extract_text_from_pdf(invoice_path)

result = extract_invoice_fields(invoice_text)

print("\nExtracted Invoice Information:")
print(result)
