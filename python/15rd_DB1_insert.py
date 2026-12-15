import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS student")

sql_create = """
CREATE TABLE student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    score INTEGER,
    address TEXT
)
"""
cur.execute(sql_create)

sql_insert = "INSERT INTO student (name, score, address) VALUES (?, ?, ?)"
students = [
    ("김하늘", 85, "고양시"),
    ("이바다", 92, "화성시"),
    ("박구름", 78, "수원시"),
    ("이강산", 66, "서울시"),
    ("저하늘", 58, "오산시"),
]
cur.executemany(sql_insert, students)

conn.commit()