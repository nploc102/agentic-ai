import sqlite3
import bcrypt
import sys

conn = sqlite3.connect("./data/users.db")
cursor = conn.cursor()

username = str(input("Username: "))
password = (input("Password: "))

cursor.execute("SELECT * FROM users WHERE username = ?", [username])
if cursor.fetchone():
    print("Username already exists.")
    conn.close()
    sys.exit(0)
    
salt = bcrypt.gensalt()
password = bcrypt.hashpw(bytes(password, "utf-8"), salt)

cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", [username, password])
conn.commit()
conn.close()