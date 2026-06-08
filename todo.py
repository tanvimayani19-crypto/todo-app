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