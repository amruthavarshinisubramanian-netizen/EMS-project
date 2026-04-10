import sqlite3

conn = sqlite3.connect('ems.db')
cursor = conn.cursor()

# admins table
cursor.execute('''
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# employees table
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    department TEXT
)
''')

# default login
cursor.execute("INSERT INTO admins (username, password) VALUES ('admin', 'admin')")

conn.commit()
conn.close()

print("Database created!")