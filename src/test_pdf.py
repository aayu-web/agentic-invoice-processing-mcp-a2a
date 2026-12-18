
import os
from src.pdf_extractor import extract_text_from_pdf

INVOICE_FOLDER = "invoices"

for file in os.listdir(INVOICE_FOLDER):

    if file.lower().endswith(".pdf"):

        file_path = os.path.join(INVOICE_FOLDER, file)

        print(f"\n{'=' * 60}")
        print(f"Processing: {file}")
        print('=' * 60)

        text = extract_text_from_pdf(file_path)

        print(text)
