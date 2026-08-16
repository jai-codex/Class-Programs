from employee import Employee


class Intern(Employee):
    def __init__(self, name, department, experience, basic_salary, duration):
        super().__init__(name, department, experience, basic_salary)
        self.duration = int(duration)

    def show_details(self):
        super().show_details()
        print("Internship Duration:", self.duration)
    
    def calculate_salary(self):
        return self.get_salary()