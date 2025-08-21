from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Task(BaseModel):
    id:int
    title:str
    completed:bool=False
    
tasks=[]

@app.get('/')
def get_tasks():
    return {'message':'welcome'}

@app.post('/tasks')
def add_tasks(task:Task):
    tasks.append(task)  
    return {'message':'task added','task':task}

@app.put('/tasks/{task_id}')
def complete_task(task_id:int):
    for task in tasks:
        if task_id ==task_id:
            task.completed=True
            return {"message": "Task completed", "task": task}
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    return {"error": "Task not found"}