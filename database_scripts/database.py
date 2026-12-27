
"""This is the function file created to provide basic functions
to the database like database connnection initialization,
add valuese to the table, taking values from table, etc. 
"""
"""The "with __ as __" this is used to make the connection
and commit it ,if it goes succesfully, and roll backs if there
is any exception or error .
"""

import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).with_name("students.db")


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row # this line tells to return as sqlite3.row instead of tuple
    return connection

""""With sqlite3.Row values can be access thorugh column name, 
otherwie it is by default in tuple form """


def initialize_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                marks INTEGER NOT NULL
            )
            """
        )
"""This command creates a table, if not exist"""

"""
Alternative code,
connection = get_connection()

try:
    connection.execute(...)
    connection.commit()
except Exception:
    connection.rollback()
    raise
finally: 
    connection.close()
# The connection is usually closed here.
"""


def add_student(roll_no: str, name: str, marks: int) -> None:
    with get_connection() as connection:
        connection.execute(
            """
            INSERT OR REPLACE INTO students (roll_no, name, marks)
            VALUES (?, ?, ?)
            """,
            (roll_no, name, marks),
        )


def get_student(roll_no: str) -> dict | None:
    with get_connection() as connection:
        row = connection.execute(
            "SELECT roll_no, name, marks FROM students WHERE roll_no = ?",
            (roll_no,),
        ).fetchone()

    if row is None:
        return None

    return dict(row)