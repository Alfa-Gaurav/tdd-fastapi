from typing import Any
from fastapi import Body, FastAPI

app = FastAPI()

todos = []


@app.get("/todos")
def get_todos():
    return todos


@app.post("/todos", status_code=201)
def create_todo(values: dict[str, Any] = Body()):
    prevId = todos[-1].id if len(todos) > 0 else 0
    new_id = prevId + 1
    todos.append({"id": new_id, "title": values.get("title")})
    return todos[-1]
