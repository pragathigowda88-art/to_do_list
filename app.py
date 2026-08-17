from pathlib import Path

DATA_FILE = Path("data/tasks.txt")


def load_tasks():
    DATA_FILE.parent.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        return []
    return [line.rstrip("\n") for line in DATA_FILE.read_text(encoding="utf-8").splitlines()]


def save_tasks(tasks):
    DATA_FILE.write_text("\n".join(tasks), encoding="utf-8")


def show_tasks(tasks):
    print("\n===== YOUR TO-DO LIST =====")
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            task = input("Enter your task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                try:
                    number = int(input("Enter task number to delete: "))
                    if 1 <= number <= len(tasks):
                        removed = tasks.pop(number - 1)
                        save_tasks(tasks)
                        print(f"Deleted: {removed}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            show_tasks(tasks)
            if tasks:
                try:
                    number = int(input("Enter completed task number: "))
                    if 1 <= number <= len(tasks):
                        if not tasks[number - 1].startswith("[Completed] "):
                            tasks[number - 1] = "[Completed] " + tasks[number - 1]
                            save_tasks(tasks)
                            print("Task marked as completed!")
                        else:
                            print("Task is already completed.")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "5":
            print("Thank you for using the To-Do List!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
