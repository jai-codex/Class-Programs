from employee import Employee


class Manager(Employee):
    def __init__(self, name, department, experience, basic_salary, bonus):
        super().__init__(name, department, experience, basic_salary)
        self.bonus = bonus

    def show_details(self):
        super().show_details()
        print("Bonus:", self.bonus)
    
    def calculate_salary(self):
        return self.get_salary() + self.bonus
        