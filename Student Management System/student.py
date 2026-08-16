from datetime import datetime


class Student:

    next_roll_no = 101

    def __init__(self, name, marks):
        self.name = name
        self.__roll_no = Student.next_roll_no
        Student.next_roll_no += 1
        self.marks = marks
        self.created_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    def get_roll_no(self):
        return self.__roll_no

    def show_details(self):
        print("--------------------")
        print("Name:", self.name)
        print("Roll No:", self.get_roll_no())
        print("Marks:", self.marks)
        print("Total:", self.calculate_total())
        print("Average:", self.calculate_average())
        print("Grade:", self.calculate_grade())
        print("Created At:", self.created_at)
        print("--------------------")

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()
        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "Fail"

    def update_marks(self):
        self.marks = []
        print("Enter new marks: ")
        for i in range(5):
            mark = int(input(f"Subject {i+1}:"))
            self.marks.append(marks)
        print("Mark updated successfully!")
