import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

try:
    cursor.execute("ALTER TABLE users ADD COLUMN security_question TEXT")
    print("Added column: security_question")
except sqlite3.OperationalError:
    print("Column security_question already exists, skipping.")

try:
    cursor.execute("ALTER TABLE users ADD COLUMN security_answer TEXT")
    print("Added column: security_answer")
except sqlite3.OperationalError:
    print("Column security_answer already exists, skipping.")

connection.commit()
connection.close()

print("Done.")