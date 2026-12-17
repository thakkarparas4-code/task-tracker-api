from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Task Tracker API")

tasks = {}

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: str = "pending"

class StatusUpdate(BaseModel):
    status: str

@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}

@app.post("/tasks")
def create_task(task: Task):
    tasks[task.task_id] = task
    return {"message": "Task added successfully", "task": task}

@app.get("/tasks")
def get_tasks(status: Optional[str] = None):
    if status:
        clean_status = status.strip().lower()
        return [task for task in tasks.values() if task.status.lower() == clean_status]
    return list(tasks.values())

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

@app.patch("/tasks/{task_id}/status")
def update_task_status(task_id: int, update: StatusUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id].status = update.status
    return {"message": "Status updated", "task": tasks[task_id]}