
from src.database import initialize_database, save_invoice

initialize_database()

sample_invoice = {
    "supplier_name": "Contoso Asia",
    "client_name": "ACME Inc",
    "invoice_number": "347003",
    "invoice_amount": 577271.99,
    "product_names": ["Speaker Cable", "Soundbar"]
}

invoice_id = save_invoice(sample_invoice, "demo-invoice-20tax-2.pdf")

print("Invoice saved successfully!")
print("Invoice ID:", invoice_id)
