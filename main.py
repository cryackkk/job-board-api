import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class VacancyCreate(BaseModel):
    title: str
    salary: str
    company: str


class Vacancy(VacancyCreate):
    id: int


def get_connection():
    conn = sqlite3.connect("jobs.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/vacancies", response_model=list[Vacancy])
def get_vacancies():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM vacancies").fetchall()
    conn.close()
    return [dict(row) for row in rows]


@app.get("/vacancies/{vacancy_id}", response_model=Vacancy)
def get_vacancy(vacancy_id: int):
    conn =  get_connection()
    row = conn.execute("SELECT * FROM vacancies WHERE id = ?", (vacancy_id,)).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return dict(row)


@app.post("/vacancies", response_model=Vacancy)
def create_vacancy(vacancy: VacancyCreate): 
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO vacancies (title, salary, company) VALUES (?, ?, ?)",
        (vacancy.title, vacancy.salary, vacancy.company),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {
        "id": new_id,
        "title": vacancy.title,
        "salary": vacancy.salary,
        "company": vacancy.company,
    }


@app.delete("/vacancies/{vacancy_id}")
def delete_vacancy(vacancy_id: int):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM vacancies WHERE id = ?", (vacancy_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return {"message": "Vacancy deleted"}


@app.put("/vacancies/{vacancy_id}", response_model=Vacancy)
def update_vacancy(vacancy_id: int, data: VacancyCreate):
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE vacancies SET title = ?, salary = ?, company = ? WHERE id = ?",
        (data.title, data.salary, data.company, vacancy_id),
    )
    conn.commit()
    updated = cursor.rowcount
    conn.close()
    if updated == 0:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return {
        "id": vacancy_id,
        "title": data.title,
        "salary": data.salary,
        "company": data.company,
    }


