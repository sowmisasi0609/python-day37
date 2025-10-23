todo_list = []

def add_task(task):
    todo_list.append(task)
    print(f"✅ Task '{task}' added!")
 
def remove_task(task):
    if task in todo_list:
        todo_list.remove(task)
        print(f"🗑️ Task '{task}' removed!")
    else:
        print("⚠️ Task not found!")

def display_tasks():
    if not todo_list:
        print("\n📂 No tasks to show!")
    else:
        print("\n📝 To-Do List:")
        for index, task in enumerate(todo_list, start=1):
            print(f"{index}. {task}")

while True:
    print("\n========== TO-DO LIST MANAGER ==========")
    print("1 Add Task")
    print("2 Remove Task")
    print("3 View Tasks")
    print("4 Exit")
    print("========================================")

    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            task = input("Enter task: ").strip()
            add_task(task)

        elif choice == 2:
            task = input("Enter task to remove: ").strip()
            remove_task(task)

        elif choice == 3:
            display_tasks()

        elif choice == 4:
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please try again.")

    except ValueError:
        print("⚠️ Please enter a valid number!")
