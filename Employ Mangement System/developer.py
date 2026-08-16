from employee import Employee


class Developer(Employee):
    def __init__(self, name, department, experience, basic_salary, language):
        super().__init__(name, department, experience, basic_salary)
        self.language = language

    def show_details(self):
        super().show_details()
        print("Programming language:", self.language)

    def calculate_salary(self):
        return self.get_salary()
        