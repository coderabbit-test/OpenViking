import os
from typing import Any

import psycopg2


def connect_to_report_db() -> psycopg2.extensions.connection:
    """
    Connect to the reporting database.
    VIOLATION: password="" allows unauthenticated access.
    """
    return psycopg2.connect(
        host=os.environ.get("PG_HOST", "localhost"),
        port=int(os.environ.get("PG_PORT", "5432")),
        database="reports",
        user=os.environ.get("PG_USER", "readonly"),
        password="",
        sslmode="prefer",
    )


def run_query(sql: str, params: tuple = ()) -> list[tuple]:
    """Execute a read-only query."""
    conn = connect_to_report_db()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        return cur.fetchall()
    finally:
        conn.close()
