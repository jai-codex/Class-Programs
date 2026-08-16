from student import Student
from menu import show_manu
from result import show_result
from file_manager import save_students, load_students
from regular import RegularStudent
from scholarship import ScholarshipStudent
from statistics import show_statistics

students = []

while True:

    show_manu()

    choice = input("Enter choice: ")

    if choice == "1":

        print("\nStudent Type:")
        print("1. Regular Student")
        print("2. Scholarship Student")

        student_type = input("Enter choice: ")

        name = input("Enter name: ")
        marks = []
        for i in range(5):
            mark = int(input(f"Enter Subject {i+1} Marks: "))
            marks.append(mark)

        if student_type == "1":
            student = RegularStudent(name, marks)
            students.append(student)
        elif student_type == "2":
            student = ScholarshipStudent(name, marks)
            students.append(student)
        else:
            print("Invalid input!")

        print("Student added successfully!")
    elif choice == "2":
        if len(students) == 0:
            print("Students not available!")
        else:
            for student in students:
                student.show_details()
    elif choice == "3":
        roll_no = int(input("Enter Roll Number: "))
        found = False
        for student in students:
            if student.get_roll_no() == roll_no:
                student.show_details()
                found = True
                break
        if not found:
            print("Student not found!")
    elif choice == "4":
        roll_no = int(input("Enter Roll No: "))
        found = False
        for student in students:
            if student.get_roll_no() == roll_no:
                student.update_marks()
                found = True
                break
        if not found:
            print("Student not found!")
    elif choice == "5":
        roll_no = int(input("Enter Roll No: "))
        found = False
        for student in students:
            if student.get_roll_no() == roll_no:
                show_result(student)
                found = True
                break
        if not found:
            print("Student not found!")
    elif choice == "6":
        roll_no = int(input("Enter Roll Number: "))
        found = False
        for student in students:
            if student.get_roll_no() == roll_no:
                students.remove(student)
                print("Student deleted successfully!")
                found = True
                break
        if not found:
            print("Student not found!")
    elif choice == "7":
        show_statistics(students)
    elif choice == "8":
        save_students(students)
    elif choice == "9":
        load_students(students)
    elif choice == "10":
        print("Thank you using!")
        break
    else:
        print("Invalid input!")
