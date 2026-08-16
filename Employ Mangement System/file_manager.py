from manager import Manager
from developer import Developer
from intern import Intern


def save_employees(employees):

    with open("employees.txt", "w") as file:

        for employee in employees:

            if employee.__class__.__name__ == "Manager":

                file.write(
                    f"Manager:{employee.get_employee_id()}:{employee.name}:{employee.department}:{employee.experience}:{employee.get_salary()}:{employee.created_at}:{employee.bonus}\n"
                )

            elif employee.__class__.__name__ == "Developer":

                file.write(
                    f"Developer:{employee.get_employee_id()}:{employee.name}:{employee.department}:{employee.experience}:{employee.get_salary()}:{employee.created_at}:{employee.language}\n"
                )

            elif employee.__class__.__name__ == "Intern":

                file.write(
                    f"Intern:{employee.get_employee_id()}:{employee.name}:{employee.department}:{employee.experience}:{employee.get_salary()}:{employee.created_at}:{employee.duration}\n"
                )

    print("Employees saved successfully!")
    
def load_employees():
    employees = []

    try:
        with open("employees.txt", "r") as file:
            for line in file:
                data = line.strip().split(":")

                emp_type = data[0]

                if emp_type == "Manager":
                    _, emp_id, name, department, experience, salary, created_at, bonus = data

                    employee = Manager(
                        name,
                        department,
                        int(experience),
                        int(salary),
                        int(bonus)
                    )

                    employee.load_data(emp_id, created_at)
                    employees.append(employee)

                elif emp_type == "Developer":
                    _, emp_id, name, department, experience, salary, created_at, language = data

                    employee = Developer(
                        name,
                        department,
                        int(experience),
                        int(salary),
                        language
                    )

                    employee.load_data(emp_id, created_at)
                    employees.append(employee)

                elif emp_type == "Intern":
                    _, emp_id, name, department, experience, salary, created_at, duration = data

                    employee = Intern(
                        name,
                        department,
                        int(experience),
                        int(salary),
                        int(duration)
                    )

                    employee.load_data(emp_id, created_at)
                    employees.append(employee)

        print("Employees Loaded Successfully!")

    except FileNotFoundError:
        print("employees.txt not found.")

    return employees