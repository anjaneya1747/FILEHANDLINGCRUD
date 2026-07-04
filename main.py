"""
CRUD - File Handling
Create
Read
Update
Delete

Rename a file
"""
#----CREATE----

from pathlib import Path

def create_file():
    filename = input("Enter the filename: ") #Superman.txt
    path = Path(filename) #c:\Users\it admin\Desktop\File handling crud\Superman.txt

    if path.exists():
        print("File already exists.")
    else:
        with open(filename, 'w') as file:
            content = input('Enter your content:')
            file.write(content)
            print("File Created....")

#----READ----

def read_file():
    filename = input("Enter the filename: ") #Spiderman.txt
    path = Path(filename) #c:\Users\it admin\Desktop\File handling crud\Superman.txt

    if path.exists():
        with open(filename, 'r') as file:
            print(file.read())

    else:
        print("File does not exist.")

#----UPDATE----

def update_file():
    filename = input ("Enter your filename:")
    path = Path(filename)

    if path.exists():
        with open(filename, 'a') as file:
            content = input("Enter your file content:")
            file.write(content)
            print("File updated successfully....")

    else:
        print("File does not exist!!")

#----DELETE----

import os

def delete_file():
    filename = input("Enter your filename:")
    path = Path(filename)

    if path.exists():
        os.remove(filename)
        print("File deleted successfully....")

    else:
        print("File does not exist!!")


#----Rename file---

def rename_file():
    old_name = input("Enter your file name: ")
    path = Path(old_name)
    if path.exists():
        new_name = input("Enter new name for your file: ")
        os.rename(old_name, new_name)
        print("File name changed...")
    else:
        print("File does not exist!!")


#-----Create Folder-----

def create_folder():
    folder_name = input("enter the folder name: ")
    path = Path(folder_name)
    if path.exists():
        print("Folder already exists")
    else:
        os.mkdir(folder_name)
        print("Folder Created!!")


#----Delete Folder----

def delete_folder():
    foldername = input("Enter your folder name : ")

    if os.path.exists(foldername):
        os.rmdir(foldername)
        print("Folder deleted successfully")
    else:
        print("Folder does not exist")




while True:
    print("----Menu----")
    print(" Press 0 for Exiting....")
    print(" Press 1 for Creating a File")
    print(" Press 2 for Reading a File")
    print(" Press 3 for Updating a File")
    print(" Press 4 for Deleting a File")
    print(" Press 5 for Renaming a File")
    print(" Press 6 for creating a folder")     #command prompt mai mkdir foldername krke bhi bana skte
    print(" Press 7 for deleting a folder")
    choice = int(input("Enter your choice: "))

    if choice == 0:
        print("Exiting....")
        break

    elif choice == 1:
        create_file()

    elif choice == 2:
        read_file()

    elif choice == 3:
        update_file()

    elif choice == 4:
        delete_file()

    elif choice == 5:
        rename_file()

    elif choice == 6:
        create_folder()

    elif choice == 7:
        delete_folder()