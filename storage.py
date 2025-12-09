
import json
import os

task_file = "tasks.json"

def load_tasks():
    if os.path.exists(task_file):
        with open(task_file, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
        with open(task_file, "w") as file:
            json.dump(tasks, file, indent=4)