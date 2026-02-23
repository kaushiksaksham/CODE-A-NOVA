def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

def main():
    tasks = []  # Our list to store strings
    
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        # 1. VIEW TASKS
        if choice == '1':
            print("\nYOUR TASKS:")
            if not tasks:
                print("List is empty!")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

        # 2. ADD TASK
        elif choice == '2':
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            print("Task added!")

        # 3. UPDATE TASK
        elif choice == '3':
            if tasks:
                task_num = int(input("Enter the task number to update: "))
                if 0 < task_num <= len(tasks):
                    new_val = input("Enter the new task description: ")
                    tasks[task_num - 1] = new_val
                    print("Updated!")
                else:
                    print("Invalid number.")
            else:
                print("Nothing to update.")

        # 4. DELETE TASK
        elif choice == '4':
            if tasks:
                task_num = int(input("Enter the task number to delete: "))
                if 0 < task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    print(f"Deleted: {removed}")
                else:
                    print("Invalid number.")
            else:
                print("Nothing to delete.")

        # 5. EXIT
        elif choice == '5':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":main()