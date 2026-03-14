from datetime import datetime

def main():

    task_tracker = []

    try:
        infile = open("task_tracker.txt", "r")
        for line in infile:
            parts = line.strip().split("|")
            if len(parts) == 4:
                task = {
                    "name": parts[0],
                    "status": parts[1],
                    "created_at": parts[2],
                    "updated_at": parts[3]
                    }
                task_tracker.append(task)

    except FileNotFoundError:
        print("No existing task_tracker.txt found. Starting with an empty task tracker.")
        task_tracker = []


    ask_user = input("Select an option: \n" 
                    "1. Show all tasks.\n"
                    "2. Show done tasks.\n"
                    "3. Show in progress tasks.\n"
                    "4. Show not done tasks.\n"
                    "5. Add, update or delete task.\n"
                    "6. Exit.\n"
                    "= "
                    )

    if ask_user == "1":
        for task in task_tracker:
            print(task)

    elif ask_user == "2":
        for task in task_tracker:
            if task.get("status") == "done":
                print(task)

    elif ask_user == "3":
        for task in task_tracker:
            if task.get("status") == "in progress":
                print(task)

    elif ask_user == "4":
        for task in task_tracker:
            if task.get("status") == "not done":
                print(task)

    elif ask_user == "5":
        action = input("Select an action: \n"
                       "1. Add task.\n"
                       "2. Update task.\n"
                       "3. Delete task.\n"
                       "= "
                       )
        if action == "1":
            name = input("Enter task name: ")
            status = input("Enter task status (done, in progress, not done): ")
            created_at = datetime.utcnow().isoformat()
            updated_at = datetime.utcnow().isoformat()
            task = {
                "name": name,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at
            }
            task_tracker.append(task)
            print("Task added successfully.")

        elif action == "2":
            name = input("Enter task name to update: ")
            for task in task_tracker:
                if task.get("name") == name:
                            status = input("Enter new task status (done, in progress, not done): ")
                            task["status"] = status
                            task["updated_at"] = datetime.utcnow().isoformat()
                            print("Task updated successfully.")
                            break
                else:
                    print("Task not found.")
            

        elif action == "3":
            name = input("Enter task name to delete: ")
            for task in task_tracker:
                if task.get("name") == name:
                    task_tracker.remove(task)
                    print("Task deleted successfully.")
                    break
            else:
                print("Task not found.")

    elif ask_user == "6":
        print("Exiting the program.")
        exit()


    with open("task_tracker.txt", "w") as outfile:
        for task in task_tracker:
            outfile.write(f"{task['name']}|{task['status']}|{task['created_at']}|{task['updated_at']}\n")


if __name__ == "__main__":
    main()