
from storage import load_tasks, save_tasks

def add_task(title, description=None):
    tasks = load_tasks()
    next_id = max([task['id'] for task in tasks], default=0) + 1
    new_task = {
        'id': next_id,
        'title': title,
        'description': description if description else "",
        'completed': False
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"[+] Task added: {title}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("[!] No tasks found.")
        return
    print("\nYour Tasks:")
    for task in tasks:
        status = "Completed" if task['completed'] else "Pending"
        desc = task['description'] if task['description'] else ""
        print(f"[{task['id']}] {task['title']} - {desc} [{status}]")

def mark_complete(task_id):
    tasks = load_tasks()
    found = False
    for task in tasks:
        if task['id'] == task_id:
            if task['completed']:
                print(f"Task {task_id} is already completed.")
            else:
                task['completed'] = True
                save_tasks(tasks)
                print(f"Task {task_id} marked as completed.")
            found = True
            break
    if not found:
        print("Task not found.")

def delete_task(task_id):
    tasks = load_tasks()
    for idx, task in enumerate(tasks):
        if task['id'] == task_id:
            del tasks[idx]
            save_tasks(tasks)
            print(f"[+] Task {task_id} deleted.")
            return
    print("Task not found.")
