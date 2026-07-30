import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

# Create the users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# Add one test account for each of your four roles
# NOTE: plain text passwords are only OK for this learning stage.
# We will replace this with proper password security in a later phase.
test_users = [
    ("farmer1", "farmer123", "farmer"),
    ("agronomist1", "agro123", "agronomist"),
    ("manager1", "manager123", "cooperative_management"),
    ("admin1", "admin123", "system_admin"),
]

for username, password, role in test_users:
    cursor.execute("""
        INSERT OR IGNORE INTO users (username, password, role)
        VALUES (?, ?, ?)
    """, (username, password, role))

connection.commit()
connection.close()

print("Users table created and test accounts added.")