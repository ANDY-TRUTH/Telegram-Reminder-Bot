# Telegram Reminder Bot (Text-based)
# Author: Andy Truth
# Description: Allows users to add, view, and remove reminders.
# All tasks are stored in tasks.json for persistence.

import json
import os

# -----------------------------
# Step 1: Load existing tasks
# -----------------------------
if os.path.exists("tasks.json"):
    with open("tasks.json", "r") as f:
        tasks = json.load(f)
else:
    tasks = []

# -----------------------------
# Step 2: Display menu
# -----------------------------
def show_menu():
    print("\n=== Telegram Reminder Bot ===")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Exit")

# -----------------------------
# Step 3: View tasks
# -----------------------------
def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    print("\nYour tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

# -----------------------------
# Step 4: Add a task
# -----------------------------
def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    save_tasks()
    print("Task added!")

# -----------------------------
# Step 5: Remove a task
# -----------------------------
def remove_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Enter the number of the task to remove: "))
        removed = tasks.pop(num - 1)
        save_tasks()
        print(f"Removed task: {removed}")
    except (ValueError, IndexError):
        print("Invalid selection.")

# -----------------------------
# Step 6: Save tasks
# -----------------------------
def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)

# -----------------------------
# Step 7: Main loop
# -----------------------------
while True:
    show_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")