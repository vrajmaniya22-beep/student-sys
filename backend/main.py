import os
from contextlib import closing

import psycopg2
from fastapi import FastAPI, HTTPException


app = FastAPI()


@app.get("/students")
def get_all_students():
    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "5432")),
            database=os.getenv("DB_NAME", "postgres"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD"),
        )
    except psycopg2.Error as error:
        raise HTTPException(
            status_code=503,
            detail="Student database unavailable; check DB_* settings",
        ) from error

    with closing(connection):
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name, course FROM students")
            return [
                {"id": student_id, "name": name, "course": course}
                for student_id, name, course in cursor.fetchall()
            ]