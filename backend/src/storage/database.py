import json
import os
import sqlite3
from datetime import datetime, timezone


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "tenderai.db")


def _get_connection():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with _get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tender_filename TEXT NOT NULL,
                bidder_filename TEXT NOT NULL,
                tender_pdf BLOB NOT NULL,
                bidder_pdf BLOB NOT NULL,
                decision TEXT,
                criteria_json TEXT,
                results_json TEXT,
                tender_text TEXT,
                bidder_text TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def create_analysis(tender_filename, tender_pdf, bidder_filename, bidder_pdf):
    now = datetime.now(timezone.utc).isoformat()

    with _get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO analyses (
                tender_filename,
                bidder_filename,
                tender_pdf,
                bidder_pdf,
                created_at,
                updated_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                tender_filename,
                bidder_filename,
                tender_pdf,
                bidder_pdf,
                now,
                now,
            ),
        )
        conn.commit()
        return cursor.lastrowid


def update_analysis_result(
    analysis_id,
    decision,
    criteria,
    results,
    tender_text,
    bidder_text,
):
    now = datetime.now(timezone.utc).isoformat()

    with _get_connection() as conn:
        conn.execute(
            """
            UPDATE analyses
            SET decision = ?,
                criteria_json = ?,
                results_json = ?,
                tender_text = ?,
                bidder_text = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                decision,
                json.dumps(criteria),
                json.dumps(results),
                tender_text,
                bidder_text,
                now,
                analysis_id,
            ),
        )
        conn.commit()


def get_analysis_files(analysis_id):
    with _get_connection() as conn:
        row = conn.execute(
            """
            SELECT tender_filename, bidder_filename, tender_pdf, bidder_pdf
            FROM analyses
            WHERE id = ?
            """,
            (analysis_id,),
        ).fetchone()

    if row is None:
        raise ValueError(f"Analysis {analysis_id} was not found.")

    return {
        "tender_filename": row["tender_filename"],
        "bidder_filename": row["bidder_filename"],
        "tender_pdf": row["tender_pdf"],
        "bidder_pdf": row["bidder_pdf"],
    }
