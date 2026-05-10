import sqlite3

# Connect to database
conn = sqlite3.connect("school.db")

# Create cursor
cursor = conn.cursor()

# Show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

tables = cursor.fetchall()

print("Tables in database:")
for table in tables:
    print(table[0])

# Close connection
conn.close()