"""
This file is used to check the data in table .
This file prints the database rows in the tuple form
in terminal, instead we can diresctly use the .db file to 
look the table (by vs code extention). 
"""

import sqlite3

connection = sqlite3.connect("students.db")

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type = 'table'"
).fetchall()

print("Tables:", tables)

rows = connection.execute(
    """
    SELECT roll_no, name, marks
    FROM students
    ORDER BY roll_no
    """
).fetchall()

print("Rows:")
for row in rows:
    print(row)

print("Integrity:", connection.execute("PRAGMA integrity_check").fetchone()[0])

connection.close()