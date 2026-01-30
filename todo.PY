
print("To-Do App Started")

tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added!\n")

def view_tasks():
    if not tasks:
        print("No tasks yet.\n")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()

def remove_task():
    view_tasks()
    if tasks:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        print("Task removed!\n")

while True:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
