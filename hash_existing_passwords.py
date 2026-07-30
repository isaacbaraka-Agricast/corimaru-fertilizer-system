import sqlite3
from werkzeug.security import generate_password_hash

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("SELECT id, username, password FROM users")
users = cursor.fetchall()

for user_id, username, plain_password in users:
    # Skip if this password is already hashed (hashed ones are long and start with a method name)
    if plain_password.startswith("pbkdf2:") or plain_password.startswith("scrypt:"):
        print(f"Skipping {username} - already hashed.")
        continue

    hashed = generate_password_hash(plain_password)
    cursor.execute("UPDATE users SET password = ? WHERE id = ?", (hashed, user_id))
    print(f"Hashed password for: {username}")

connection.commit()
connection.close()

print("\nDone. All plain text passwords have been converted to secure hashes.")