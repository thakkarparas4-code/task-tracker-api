from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI(title="Task Tracker API")

tasks = []

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

class StatusUpdate(BaseModel):
    status: Literal["pending", "in_progress", "completed"]

@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task.dict())
    return {"message": "Task added successfully", "task": task}

@app.get("/tasks")
def get_tasks(status: Optional[Literal["pending", "in_progress", "completed"]] = None):
    if status:
        return [t for t in tasks if t["status"] == status]
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["task_id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/status")
def update_task_status(task_id: int, update: StatusUpdate):
    for task in tasks:
        if task["task_id"] == task_id:
            task["status"] = update.status
            return {"message": "Status updated", "task": task}
    raise HTTPException(status_code=404, detail="Task not found")