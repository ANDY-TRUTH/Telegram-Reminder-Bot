# Telegram Reminder Bot (iOS-safe version)
# Author: Andy Truth
# Description: A text-based reminder bot that works safely on iOS.

import json
import os

# -----------------------------
# Step 1: Get script directory (IMPORTANT for iOS)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(BASE_DIR, "tasks.json")

# -----------------------------
# Step 2: Load existing tasks
# -----------------------------
if os.path.exists(TASKS_FILE):
    with open(TASKS_FILE, "r") as f:
        tasks = json.load(f)
else:
    tasks = []

# -----------------------------
# Step 3: Display menu
# -----------------------------
def show_menu():
    print("\n=== Telegram Reminder Bot ===")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Exit")

# -----------------------------
# Step 4: View tasks
# -----------------------------
def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

# -----------------------------
# Step 5: Add a task
# -----------------------------
def add_task():
    task = input("Enter your task: ")
    if task.strip() == "":
        print("Task cannot be empty.")
        return
    tasks.append(task)
    save_tasks()
    print("Task added successfully.")

# -----------------------------
# Step 6: Remove a task
# -----------------------------
def remove_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Enter task number to remove: "))
        removed = tasks.pop(num - 1)
        save_tasks()
        print(f"Removed task: {removed}")
    except (ValueError, IndexError):
        print("Invalid selection.")

# -----------------------------
# Step 7: Save tasks (SAFE)
# -----------------------------
def save_tasks():
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# -----------------------------
# Step 8: Main loop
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
        print("Invalid choice.")