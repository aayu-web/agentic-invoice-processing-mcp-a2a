
from src.process_invoice import process_invoice

invoice_path = "invoices/demo-invoice-20tax-2.pdf"

result = process_invoice(invoice_path)

print("\nInvoice processed successfully!")
print("Invoice ID:", result["invoice_id"])
print("Invoice Details:", result["invoice_data"])
