
tasks = []

print("===== TO-DO LIST APP =====")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks):
                status = "Done" if task["completed"] else "Pending"
                print(f"{i + 1}. {task['task']} - {status}")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            num = int(input("Enter task number to complete: "))

            if 1 <= num <= len(tasks):
                tasks[num - 1]["completed"] = True
                print("Task completed!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task deleted!")
            else:
                print("Invalid task number.")

    elif choice == "5":
        print("Thank you for using To-Do List App!")
        break

    else:
        print("Invalid choice. Please try again.")
