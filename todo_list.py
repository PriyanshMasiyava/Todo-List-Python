# ============================
#      TO-DO LIST PROJECT
# ============================

# List to store tasks
tasks = []


# Function to add a task
def add_task():
    task = input("Enter the task: ").strip()

    if task:
        tasks.append(task)
        print("✅ Task added successfully!")
    else:
        print("❌ Task cannot be empty.")


# Function to view all tasks
def view_tasks():
    if not tasks:
        print("\n📋 No tasks available.")
    else:
        print("\n----- Your Tasks -----")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


# Function to update a task
def update_task():
    if not tasks:
        print("\n📋 No tasks available to update.")
        return

    view_tasks()

    try:
        task_no = int(input("\nEnter task number to update: "))

        if 1 <= task_no <= len(tasks):
            new_task = input("Enter new task: ").strip()

            if new_task:
                tasks[task_no - 1] = new_task
                print("✅ Task updated successfully!")
            else:
                print("❌ Task cannot be empty.")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


# Function to delete a task
def delete_task():
    if not tasks:
        print("\n📋 No tasks available to delete.")
        return

    view_tasks()

    try:
        task_no = int(input("\nEnter task number to delete: "))

        if 1 <= task_no <= len(tasks):
            removed_task = tasks.pop(task_no - 1)
            print(f"✅ '{removed_task}' deleted successfully!")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


# Main Program
while True:

    print("\n==========================")
    print("      TO-DO LIST MENU")
    print("==========================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("\n👋 Thank you for using the To-Do List Program!")
        break

    else:
        print("❌ Invalid choice! Please select between 1 and 5.")