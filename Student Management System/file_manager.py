from student import Student


def save_students(students):
    file = open("Students.txt", "w")
    for student in students:

        marks = ",".join(map(str, student.marks))
        file.write(f"{student.name}:{student.get_roll_no()}:{marks}\n")
    file.close()
    print("Students saved successfully!")


def load_students(students):
    students = []
    try:
        file = open("Students.txt", "r")
        for line in file:
            name, roll_no, marks = line.strip().split(":")
            marks = list(map(int, marks.split(",")))
            student = Student(name, marks)
            student.__student__roll_no = int(roll_no)
            students.append(student)
        file.close()
        print("Students loaded successfully!")
    except FileNotFoundError:
        print("Students.txt not found!")
    return students
