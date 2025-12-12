import json
import os
from datetime import datetime

# File to store tasks
FILE_NAME = "my_tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

# Save tasks
def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# Display tasks nicely
def display_tasks(tasks, filter_status=None):
    if not tasks:
        print("No tasks to show!")
        return

    filtered = tasks
    if filter_status:
        filtered = [t for t in tasks if t['status'] == filter_status]

    # Sort by due date first
    filtered.sort(key=lambda x: x['due_date'])

    print("\n--- TO-DO LIST ---")
    for idx, t in enumerate(filtered, start=1):
        status_symbol = "✔️" if t['status'] == "Completed" else "❌"
        print(f"{idx}. {t['name']} | Due: {t['due_date']} | Priority: {t['priority']} | Status: {t['status']} {status_symbol}")
    print("-------------------")

# Add a task
def add_task(tasks):
    name = input("Enter task name: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")
    priority = input("Enter priority (High/Medium/Low): ").capitalize()
    task = {"name": name, "due_date": due_date, "priority": priority, "status": "Pending"}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")

# Remove a task
def remove_task(tasks):
    display_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            save_tasks(tasks)
            print(f"Task '{removed['name']}' removed!")
        else:
            print("Invalid number.")
    except ValueError:
        print("Enter a valid number.")

# Mark task as completed
def mark_completed(tasks):
    display_tasks(tasks, filter_status="Pending")
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark completed: "))
        if 1 <= num <= len(tasks):
            tasks[num-1]['status'] = "Completed"
            save_tasks(tasks)
            print(f"Task '{tasks[num-1]['name']}' marked as completed!")
        else:
            print("Invalid number.")
    except ValueError:
        print("Enter a valid number.")

# Sort by priority
def view_by_priority(tasks):
    if not tasks:
        print("No tasks to show!")
        return
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    tasks_sorted = sorted(tasks, key=lambda x: priority_order.get(x['priority'], 4))
    display_tasks(tasks_sorted)

# Main program
def main():
    tasks = load_tasks()
    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. Remove Task")
        print("5. Mark Task as Completed")
        print("6. View Tasks by Priority")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            display_tasks(tasks)
        elif choice == '3':
            display_tasks(tasks, filter_status="Pending")
        elif choice == '4':
            remove_task(tasks)
        elif choice == '5':
            mark_completed(tasks)
        elif choice == '6':
            view_by_priority(tasks)
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
