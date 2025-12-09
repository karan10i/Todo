from task_manager import add_task, list_tasks, mark_complete, delete_task

def display_menu():
    print("1. List All Tasks")
    print("2. Add New Task")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Exit")

def main():
    while True:
        display_menu()
        user_input = input("Select an option (1-5): ")
        if user_input not in {"1", "2", "3", "4", "5"}:
            print("Invalid option. Please select a number between 1 and 5.")
            continue
        if user_input == "1":
            list_tasks()
        elif user_input == "2":
            title = input("Task Title: ")
            if not title:
                print("[!] Task title cannot be empty.")
                continue
            desc = input("Task Description (optional): ").strip()
            due_date = input("Due Date (YYYY-MM-DD, optional): ").strip()
            add_task(title, desc, due_date)
        elif user_input == "3":
            task_id_input = input("Enter Task ID to mark as complete: ")
            if not task_id_input.isdigit():
                print("Please enter a valid integer for Task ID.")
                continue
            task_id = int(task_id_input)
            mark_complete(task_id)
        elif user_input == "4":
            task_id_input = input("Enter Task ID to delete: ")
            if not task_id_input.isdigit():
                print("Enter a valid integer for Task ID.")
                continue
            task_id = int(task_id_input)
            delete_task(task_id)
        elif user_input == "5":
            print(" tasks are saved in tasks.json.")
            break

if __name__ == "__main__":
    main()
