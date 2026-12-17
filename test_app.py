from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_home():
    res = client.get("/")
    assert res.status_code == 200

def test_create_and_get_task():
    res = client.post("/tasks", json={
        "task_id": 1,
        "title": "DevOps Exam",
        "description": "Complete practical",
        "status": "pending"
    })
    assert res.status_code == 200
    assert client.get("/tasks/1").status_code == 200