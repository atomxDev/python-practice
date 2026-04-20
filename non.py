import os
import sys

def create_folder():
    # Check if a folder name was provided in the command line
    if len(sys.argv) < 2:
        print("Usage: python script.py <folder_name>")
        sys.exit(1)

    # Get the folder name from the first argument
    folder_name = sys.argv[1]

    try:
        # Create the directory (and any parent directories if needed)
        # exist_ok=True prevents an error if the folder already exists
        os.makedirs(folder_name, exist_ok=True)
        print(f"Successfully created folder: {folder_name}")
    except OSError as e:
        print(f"Error creating folder {folder_name}: {e}")

if __name__ == "__main__":
    create_folder()
<<<<<<< HEAD
print(1+1000)    
print(33+222)
=======
print(1+1000)
c = c
>>>>>>> feature1
