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
        
    # Temporary testing block
if __name__ == "__main__":
    # 1. Load existing tasks from tasks.txt
    current_tasks = load_tasks()
    
    # 2. View current tasks
    print("--- Initial Read ---")
    display_tasks(current_tasks)
    
    # 3. Add a new task
    print("\n--- Test Adding a Task ---")
    add_task(current_tasks)
    
    # 4. View tasks again to verify it saved
    print("\n--- Final Read Verification ---")
    display_tasks(current_tasks)