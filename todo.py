import os

# The name of the file where tasks will be stored
FILENAME = "tasks.txt"

def load_tasks():
    """Reads tasks from the storage file and returns them as a list."""
    # Check if the file exists yet; if not, return an empty list
    if not os.path.exists(FILENAME):
        return []
    
    tasks = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                # strip() removes the newline character (\n) from the end of each line
                clean_task = line.strip()
                if clean_task:  # Avoid adding accidental empty lines
                    tasks.append(clean_task)
    except IOError:
        print("Error: Could not read from the storage file.")
        return []
        
    return tasks

def save_tasks(tasks):
    """Overwrites the storage file with the current list of tasks."""
    try:
        with open(FILENAME, "w") as file:
            for task in tasks:
                file.write(f"{task}\n")
    except IOError:
        print("Error: Could not save changes to the storage file.")
        
def display_tasks(tasks):
    """Prints the current list of tasks with index numbers."""
    if not tasks:
        print("\nYour to-do list is empty!")
        return
    
    print("\n" + "="*10 + " YOUR TASKS " + "="*10)
    # enumerate(..., 1) starts our numbering at 1 instead of 0 for the user
    for index, task in enumerate(tasks, 1):
        print(f"{index}. {task}")
    print("="*32)

def add_task(tasks):
    """Prompts user for a new task, adds it to the list, and saves to file."""
    new_task = input("\nEnter the task description: ").strip()
    
    if not new_task:
        print("Error: Task description cannot be empty!")
        return
        
    tasks.append(new_task)
    save_tasks(tasks)  # Commit change to tasks.txt
    print(f"Success: '{new_task}' has been added.")
        
def update_task(tasks):
    """Modifies an existing task description based on its list index."""
    display_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("\nEnter the number of the task you want to update: "))
        # Convert 1-based user choice back to 0-based Python index
        index = choice - 1
        
        if 0 <= index < len(tasks):
            new_description = input("Enter the new task description: ").strip()
            if not new_description:
                print("Error: Description cannot be empty.")
                return
            
            old_task = tasks[index]
            tasks[index] = new_description
            save_tasks(tasks)
            print(f"Success: Changed '{old_task}' to '{new_description}'.")
        else:
            print("Error: That task number does not exist.")
            
    except ValueError:
        print("Error: Please enter a valid numerical index number.")

def delete_task(tasks):
    """Removes a task entirely from the list and storage file."""
    display_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("\nEnter the number of the task you want to delete: "))
        index = choice - 1
        
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            save_tasks(tasks)
            print(f"Success: '{removed_task}' has been removed.")
        else:
            print("Error: That task number does not exist.")
            
    except ValueError:
        print("Error: Please enter a valid numerical index number.")

def main():
    """Main application loop coordinating user choice interfaces."""
    print("Welcome to your Git-Tracked To-Do List Manager!")
    tasks = load_tasks()
    
    while True:
        print("\n" + "="*15 + " MENU " + "="*15)
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit Application")
        print("="*36)
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            update_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Error: Invalid options. Choose an integer from 1 to 5.")

if __name__ == "__main__":
    main()