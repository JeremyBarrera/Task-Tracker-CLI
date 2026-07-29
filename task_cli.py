import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

def load_task():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_task(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_task()
    new_id = max([task["id"] for task in tasks], default=0) + 1
    new_task = {
        "id": new_id,
        "description": description,
        "createdAt": datetime.now().isoformat(),
        "updatedAt": datetime.now().isoformat(),
        "status":"todo"
    }
    tasks.append(new_task)
    save_task(tasks)
    print(f"Task added: {new_task['description']} (ID: {new_task['id']})")

def list_tasks(status_filter=None):
    tasks = load_task()
    found = False

    for t in tasks:
        if status_filter is None or t["status"] == status_filter:
            print(f"[{t['id']}] {t['description']} - {t['status']} created at: {t['createdAt']} edited: {t['updatedAt']}")
            found = True

    if not found:
        print("No task found")

def update_task(task_id, task_description):
    tasks = load_task()
    for t in tasks:
        if t["id"] == task_id:
            t["description"] = task_description
            t["updatedAt"] = datetime.now().isoformat()
            save_task(tasks)
            print(f"Task updated {task_id}")
            return
    print(f"Task {task_id} not found")

def set_status(task_id,status):
    tasks = load_task()
    for t in tasks:
        if t["id"] == task_id:
            t["status"] = status
            t["updatedAt"] = datetime.now().isoformat()
            save_task(tasks)
            print(f"Task {task_id} marked as {status}")
            return
    print(f"Task {task_id} not found")

def delete_task(task_id):
    tasks = load_task()
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            save_task(tasks)
            print(f"Task {task_id} deleted")
            return
    print(f"Task {task_id} not found")

def main():
    if len(sys.argv) < 2:
        print("Usage: task-cli <command> [args]")
        return

    command = sys.argv[1]
    args = sys.argv[2:]

    if command == "add":
        add_task(args[0])
    elif command == "update":
        update_task(int(args[0]), args[1])
    elif command == "delete":
        delete_task(int(args[0]))
    elif command == "mark-in-progress":
        set_status(int(args[0]), "in-progress")
    elif command == "mark-done":
        set_status(int(args[0]), "done")
    elif command == "list":
        if args:
            list_tasks(args[0])
        else:
            list_tasks()
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()