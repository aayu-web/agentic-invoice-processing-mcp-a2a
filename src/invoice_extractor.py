
import time
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = "gemini-3.6-flash"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def extract_invoice_fields(invoice_text: str) -> dict:

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
    Extract the following information from this invoice:

    1. Supplier name
    2. Client name
    3. Invoice number
    4. Invoice amount (final total payable)
    5. Product names

    Return the result as a JSON object using these keys:

    supplier_name (string)
    client_name (string)
    invoice_number (string)
    invoice_amount (float)
    product_names (list of strings)

    If any information is missing, return null for that field.

    Important:
    - Extract the final invoice total, not the subtotal.
    - Do not confuse the supplier with the client.
    - Include all identifiable product names.

    Invoice text:
    {invoice_text}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "response_mime_type": "application/json"
                }
            )

            result = json.loads(response.text)
            return result

        except Exception as e:
            if attempt == 2:
                raise

            print(f"Attempt {attempt + 1} failed: {e}")
            print("Retrying in 5 seconds...")
            time.sleep(5)
