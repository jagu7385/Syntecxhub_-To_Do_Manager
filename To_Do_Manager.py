import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if not os.path.exists(TASKS_FILE):
        return [] 

    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: tasks.json is corrupted. Starting fresh.")
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks):
    title = input("Enter task title: ")
    tag = input("Enter tag (optional): ")
    due = input("Enter due date (optional): ")

    task = {
        "title": title,
        "done": False,
        "tag": tag if tag else None,
        "due": due if due else None
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for i, t in enumerate(tasks, 1):
        status = "✔️" if t["done"] else "❌"
        tag = f" | Tag: {t['tag']}" if t["tag"] else ""
        due = f" | Due: {t['due']}" if t["due"] else ""
        print(f"{i}. [{status}] {t['title']}{tag}{due}")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        idx = int(input("Enter task number to delete: ")) - 1
        if idx < 0 or idx >= len(tasks):
            print("Invalid task number.")
            return
        removed = tasks.pop(idx)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")
    except ValueError:
        print("Please enter a valid number.")


def mark_done(tasks):
    view_tasks(tasks)
    try:
        idx = int(input("Enter task number to mark done: ")) - 1
        if idx < 0 or idx >= len(tasks):
            print("Invalid task number.")
            return
        tasks[idx]["done"] = True
        save_tasks(tasks)
        print(f"Marked as done: {tasks[idx]['title']}")
    except ValueError:
        print("Please enter a valid number.")


def menu():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST MANAGER ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()
