def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task, status = line.strip().split("|")
                tasks.append({"task": task, "done": status == "1"})
    except FileNotFoundError:
        pass
    return tasks


def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            status = "1" if task["done"] else "0"
            file.write(task["task"] + "|" + status + "\n")


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet 📭")
        return

    for index, task in enumerate(tasks, start=1):
        status = "✅" if task["done"] else "❌"
        print(f"{index}. {task['task']} {status}")


def add_task(tasks):
    task_name = input("Enter task: ")
    tasks.append({"task": task_name, "done": False})
    save_tasks(tasks)
    print("Task added 🎉")


def mark_done(tasks):
    show_tasks(tasks)
    try:
        choice = int(input("Task number to mark done: "))
        tasks[choice - 1]["done"] = True
        save_tasks(tasks)
        print("Task completed ✅")
    except (ValueError, IndexError):
        print("Invalid choice ❌")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO DO APP ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task done")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid option ❌")


main()
