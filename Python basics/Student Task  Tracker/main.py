import json

tasks = []

# Load previously saved tasks
try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    pass

while True:
    print("\n--- Student Task Tracker ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ").strip()

        if task:
            tasks.append({
                "task": task,
                "completed": False
            })
            print("Task added successfully!")
        else:
            print("Please enter a task.")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "Pending"
                print(f'{i}. {task["task"]} - {status}')

    elif choice == "3":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f'{i}. {task["task"]}')

            try:
                number = int(input("Enter task number: "))

                if 1 <= number <= len(tasks):
                    tasks[number - 1]["completed"] = True
                    print("Task marked as completed!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Tasks saved. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
        continue

    # Save tasks after each change
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)