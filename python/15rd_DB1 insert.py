import sqlite3
conn = sqlite3.connect("school.db")
cur = conn.cursor()
 
sql = "INSERT INTO student (name, score) VALUES (?, ?)"
cur.execute(sql, ("김하늘", 85))
 
students = [("이바다", 92), ("박구름", 78)]
cur.executemany(sql, students)
 
conn.commit()  