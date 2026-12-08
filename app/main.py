
import os
from contextlib import asynccontextmanager

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel


def connect():
    return psycopg.connect(os.environ["DATABASE_URL"])


@asynccontextmanager
async def lifespan(app):
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title TEXT NOT NULL
            )
        """)
    yield


app = FastAPI(lifespan=lifespan)


class Task(BaseModel):
    title: str


@app.get("/health")
def health():
    with connect() as conn:
        conn.execute("SELECT 1")
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks():
    with connect() as conn:
        return conn.execute(
            "SELECT id, title FROM tasks ORDER BY id"
        ).fetchall()


@app.post("/tasks", status_code=201)
def add_task(task: Task):
    with connect() as conn:
        row = conn.execute(
            "INSERT INTO tasks(title) VALUES (%s) RETURNING id",
            (task.title,),
        ).fetchone()
    return {"id": row[0], "title": task.title}

