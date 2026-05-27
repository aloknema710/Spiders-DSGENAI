from pathlib import Path

def readfilesandfolders():
    path = Path('')
    items = list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    
    try:
        """Create a new file with user input."""
        readfilesandfolders()
        name = input("Please tell your file name:")
        p = Path(name)
        if not p.exists() and p.is_file():
            with open(p, 'w') as fs:
                content = input("Please enter the content of the file:")
                fs.write(content)
            print(f"File '{name}' created successfully.")
        else:
            print(f"File '{name}' already exists.")    
    
    except Exception as e:
        print(f"An error occurred: {e}")

def readfile():
    try:
        """Read the content of a file."""
        readfilesandfolders()
        file = input("Please enter the file name to read:")
        p = Path(file)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs: 
                data = fs.read()
            print(f"Content of '{file}':\n{data}")
        else:
            print(f"File '{file}' does not exist or is not a file.")

    except Exception as err:
        print("An error ouccured as {err}")    

def updatefile():
    try:
        readfilesandfolders()
        file = input("Please enter the file name to update:")
        p = Path(file)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of your file :-")
            print("press 2 for overwriting the data of your file")
            print("press 3 for appending some data in your file")

        res = int(input("Please enter your choice: "))

        if res == 1:
            new_name = input("Please enter the new name for your file: ")
            p2 = p.with_name(new_name)
            p.rename(p2)
            print(f"File renamed to '{new_name}' successfully.")

        elif res == 2:
            with open(p, 'w') as fs:
                content = input("Please enter the new content to overwrite the file:")
                fs.write(content)
            print(f"File '{file}' overwritten successfully.")

        elif res == 3:
            with open(p, 'a') as fs:
                content = input("Please enter the content to append to the file:")
                fs.write(content)
            print(f"Content appended to '{file}' successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")        


def deletefile():
    try:
        readfilesandfolders()
        file = input("Please enter the file name to delete:")
        p = Path(file)
        if p.exists() and p.is_file():
            p.unlink()
            print(f"File '{file}' deleted successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")    

print("press 1 to create a file")
print("press 2 to read a file")
print("press 3 to update a file")
print("press 4 to delete a file")

choice = input("Please enter your choice: ")
if choice == '1':
    createfile()

elif choice == '2':
    readfile()

elif choice == '3':
    updatefile()

else:
    deletefile()