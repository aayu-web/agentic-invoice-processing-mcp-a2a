from PyPDF2 import PdfReader
def extract_text_from_pdf(file_path:str)-> str:
    """
    Extract text from all pages of a PDF"""
    reader = PdfReader(file_path)

    extracted_text = ""
    for page in reader.pages:
        extracted_text += page.extract_text()
    return extracted_text