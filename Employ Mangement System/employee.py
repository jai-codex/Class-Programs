from datetime import datetime


class Employee:

    next_employee_id = 1001

    def __init__(self, name, department, experience, basic_salary):
        self.name = name
        self.department = department
        self.experience = int(experience)
        self.__basic_salary = int(basic_salary)
        self.__employee_id = Employee.next_employee_id
        Employee.next_employee_id += 1
        self.created_at = datetime.now().strftime("%d-%m-%Y %H-%M-%S")

    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__basic_salary

    def set_salary(self, salary):
        self.__basic_salary = salary    

    def show_details(self):
        print("------ EMPLOYEE DETAILS ------")
        print("Employee ID:", self.get_employee_id())
        print("Name:", self.name)
        print("Department:", self.department)
        print("Experience:", self.experience)
        print("Basic Salary:", self.get_salary())
        print("Created At:", self.created_at)

    def load_data(self, employee_id, created_at):
        self.__employee_id = int(employee_id)
        self.created_at = created_at

        if Employee.next_employee_id <= int(employee_id):
             Employee.next_employee_id = int(employee_id) + 1