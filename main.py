#To_Do_List
# কাজগুলো সংরক্ষণের জন্য একটি খালি লিস্ট
tasks = []

def add_task(task_name):
    """
    লিস্টে একটি নতুন কাজ যোগ করে।
    """
    task = {"name": task_name, "completed": False}
    tasks.append(task)
    print(f"'{task_name}' Task has been added.")

def view_tasks():
    """
    সকল কাজগুলো দেখায়।
    """
    print("\nYour Tasks:")
    print("----------------")
    if not tasks:
        print("NO TASKS ADDED YET.")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "✓" if task["completed"] else " "
            print(f"{index}. [{status}] {task['name']}")
    print("----------------")

def mark_as_completed(task_index):
    """
    একটি কাজকে সম্পন্ন হয়েছে হিসেবে চিহ্নিত করে।
    """
    if 1 <= task_index <= len(tasks):
        tasks[task_index - 1]["completed"] = True
        print(f"'{tasks[task_index - 1]['name']}' Task has been marked as completed.")
    else:
        print("Unvalid task number.")
        
        

def main_menu():
    while True:
        print("\nWelcome to To Do List:")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Mark a task as completed.")
        print("4. Exit the program.")
        
        choice = input("Give your choice number: ")
        
        if choice == '1':
            task_name = input("Give task name: ")
            add_task(task_name)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            view_tasks()
            try:
                task_num = int(input("Which work has beed been completed give that number: "))
                mark_as_completed(task_num)
            except ValueError:
                print("Wrong input. Please enter a valid task number.")
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Unvalid choice. Please try again with a valid option number (1-4).")

# প্রোগ্রাম শুরু করার জন্য main_menu ফাংশন কল করা
if __name__ == "__main__":
    main_menu()