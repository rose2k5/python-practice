# Basic pattern to connect (or create) a database file:

import sqlite3
# connects to a database file(creates it if it doesn't exist yet)
connection = sqlite3.connect("school_enquiries.db")

# cussor is like a "tool", for actually running SQL commands against the database.
cursor = connection.cursor()

# inside the parentheses, each line defines one column: column_name DATA_TYPE
cursor.execute("""
CREATE TABLE IF NOT EXISTS enquiries (
    id INTEGER PRIMARY KEY,
    name TEXT,
    question TEXT,
    status TEXT,
    created_at TEXT
)
""")
connection.commit()Pass