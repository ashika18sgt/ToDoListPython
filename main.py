tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

        file = open("tasks.txt", "a")
        file.write(task + "\n")
        file.close()

        print("Task Added!")

    elif choice == "2":
        print("\nTasks:")
        for i in range(len(tasks)):
            print(i + 1, tasks[i])

    elif choice == "3":
        number = int(input("Enter task number to delete: "))

        if number <= len(tasks):
            tasks.pop(number - 1)
            print("Task Deleted!")
        else:
            print("Invalid Number")

    elif choice == "4":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")