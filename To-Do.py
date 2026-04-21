FILE_NAME = "tasks.txt"


# Load tasks from file
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]
    except FileNotFoundError:
        return []


# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


# Show all tasks
def show_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks available\n")
        return

    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()


# Main program
def main():
    tasks = load_tasks()

    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. View Tasks")
        print("4. Save & Exit")

        choice = input("Choose an option: ")

        # Add task
        if choice == "1":
            task = input("Enter a task: ")
            tasks.append(task)
            print("✅ Task added!")

        # Delete task
        elif choice == "2":
            show_tasks(tasks)
            try:
                index = int(input("Enter task number to delete: "))
                if 1 <= index <= len(tasks):
                    removed = tasks.pop(index - 1)
                    print(f"❌ Removed: {removed}")
                else:
                    print("⚠ Invalid task number")
            except ValueError:
                print("⚠ Please enter a valid number")

        # Show tasks
        elif choice == "3":
            show_tasks(tasks)

        # Save and exit
        elif choice == "4":
            save_tasks(tasks)
            print("💾 Saved to file. Exiting...")
            break

        else:
            print("⚠ Invalid choice")


main()