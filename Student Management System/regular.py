from student import Student


class RegularStudent(Student):
    def __init__(Self, name, marks):
        super().__init__(name, marks)

    def show_details(self):
        super().show_details()
        print("Student Type: Regular")
