import sqlite3

conn = sqlite3.connect("jobs.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS vacancies (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        salary TEXT NOT NULL,
        company TEXT NOT NULL
    )
""")

conn.execute("INSERT INTO vacancies (title, salary, company) VALUES(?, ?, ?)",
             ("python developer", "$3000", "Google"))
conn.execute("INSERT INTO vacancies (title, salary, company) VALUES (?, ?, ?)",
             ("data scientist", "$5000", "Amazon"))
conn.commit()
conn.close()

