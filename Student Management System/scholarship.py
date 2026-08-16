from student import Student


class ScholarshipStudent(Student):
    def __init__(Self, name, marks):
        super().__init__(name, marks)

    def scholarship_amount(self):
        average = self.calculate_average()

        if average >= 90:
            return 10000
        elif average >= 80:
            return 5000
        else:
            return 0

    def show_details(self):
        super().show_details()
        print("Student Type: Scholarship")
        print("Scholarship Amount :", self.scholarship_amount())
