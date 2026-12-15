import sqlite3
conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("SELECT id, name, score FROM student")
rows = cur.fetchall() 
 
for row in rows:
    print(row)
 
conn.close()