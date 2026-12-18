
import sqlite3
import json

DATABASE_NAME = "invoices.db"


def initialize_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_name TEXT,
            client_name TEXT,
            invoice_number TEXT,
            invoice_amount REAL,
            product_names TEXT,
            source_file TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()



def save_invoice(invoice_data: dict, source_file: str):
    connection = sqlite3.connect(DATABASE_NAME)

    try:
        cursor = connection.cursor()

        supplier = invoice_data.get("supplier_name")
        invoice_number = invoice_data.get("invoice_number")

        cursor.execute("BEGIN IMMEDIATE")

        if supplier and invoice_number:
            cursor.execute("""
                SELECT id FROM invoices
                WHERE LOWER(TRIM(supplier_name)) = LOWER(TRIM(?))
                AND LOWER(TRIM(invoice_number)) = LOWER(TRIM(?))
                LIMIT 1
            """, (supplier, invoice_number))

            existing = cursor.fetchone()

            if existing:
                connection.commit()
                return {
                    "invoice_id": existing[0],
                    "duplicate": True
                }

        cursor.execute("""
            INSERT INTO invoices (
                supplier_name,
                client_name,
                invoice_number,
                invoice_amount,
                product_names,
                source_file
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            supplier,
            invoice_data.get("client_name"),
            invoice_number,
            invoice_data.get("invoice_amount"),
            json.dumps(invoice_data.get("product_names")),
            source_file
        ))

        invoice_id = cursor.lastrowid
        connection.commit()

        return {
            "invoice_id": invoice_id,
            "duplicate": False
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_invoices():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()
    cursor.execute("""
        SELECT * FROM invoices
        ORDER BY id DESC
    """)

    invoices = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return invoices


def get_invoice_by_id(invoice_id: int):
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM invoices WHERE id = ?",
        (invoice_id,)
    )

    invoice = cursor.fetchone()
    connection.close()

    return dict(invoice) if invoice else None


def search_invoices(supplier_name: str = "", invoice_number: str = ""):
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    query = "SELECT * FROM invoices WHERE 1=1"
    params = []

    if supplier_name:
        query += " AND supplier_name LIKE ?"
        params.append(f"%{supplier_name}%")

    if invoice_number:
        query += " AND invoice_number LIKE ?"
        params.append(f"%{invoice_number}%")

    query += " ORDER BY id DESC"

    cursor.execute(query, params)

    invoices = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return invoices



def find_duplicate_invoices():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM invoices
            WHERE supplier_name IS NOT NULL
              AND TRIM(supplier_name) != ''
              AND invoice_number IS NOT NULL
              AND TRIM(invoice_number) != ''
              AND (
                  LOWER(TRIM(supplier_name)),
                  LOWER(TRIM(invoice_number))
              ) IN (
                  SELECT
                      LOWER(TRIM(supplier_name)),
                      LOWER(TRIM(invoice_number))
                  FROM invoices
                  WHERE supplier_name IS NOT NULL
                    AND TRIM(supplier_name) != ''
                    AND invoice_number IS NOT NULL
                    AND TRIM(invoice_number) != ''
                  GROUP BY
                      LOWER(TRIM(supplier_name)),
                      LOWER(TRIM(invoice_number))
                  HAVING COUNT(*) > 1
              )
            ORDER BY supplier_name, invoice_number, id
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()

