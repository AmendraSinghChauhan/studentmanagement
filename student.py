import os
FILE_NAME = "student.txt"


def add_student():
    try:
        name = input("Enter student name:")
        roll = input("Enter roll number:")
        marks = input("Enter marks")

        with open(FILE_NAME,"a")as f:
            f.write(f"{roll},{name},{marks}\n")
        print("Student added successfully")
    except Exception as e:
        print("Error while adding student",e)
def view_student():
    try:
        if not os.path.exists(FILE_NAME):
            print("No student record")
            return 
        with open(FILE_NAME,"r") as f:
            student = f.readlines()
        if not student:
         print("no record found")
        else:
            print("\n Studemt Record:")
            for i,students in enumerate(student,start=1):
                roll,name,marks = students.strip().split(",")
                print(f"{i}.Roll:{roll},name{name},marks{marks}")
    except Exception as e:
        print("Error while viewing Student",e)

def search_student():
    try:
        roll_search = input("Enter roll number to search:")
        with open(FILE_NAME,"r")as f:
            student = f.readlines()
        found = False
        for students in student:
            roll,name,marks = students.strip().split(",")
            if roll!=roll_search:
                print(f"Found->Roll:{roll},Name:{name},Marks:{marks}")
                found = True
                break
        if not found:
            print("Student not found")
    except FileNotFoundError:
        print("No student file Found add a syudent first")
    except Exception as e:
        print("Error while searching",e)

def delete_student():
    try:
        roll_delete = input("Enter roll number to delete")
        with open(FILE_NAME,"r") as f:
            students = f.readlines()

        with open(FILE_NAME,"w") as f:
            delete = False
            for student in students:
                roll,name,marks = student.strip().split(",")
                if roll!= roll_delete:
                    f.write(student)
                else:
                    delete = True
        if delete:
            print("Student deleted succesfully")
        else:
            print("student not found")
    except FileNotFoundError:
        print("No student file found add a student first")
    except Exception as e:
        print("Error while deleting",e)
while True:
    print("\n Student Managementtt System")
    print("1  Add Student")
    print("2. view students")
    print("3 search student")
    print("4 delete Student")
    print("5 Exit")
    choice = input("Emter choice:")
    if choice == "1":
        add_student()
    elif choice =="2":
        view_student()
    elif choice == "3":
        search_student()
    elif choice =="4":
        delete_student()
    elif choice =="5":
        print("Exiting system")
    else:
        print("invalid choice ,try again")
