from menu import show_menu
from employee import Employee
from manager import Manager
from developer import Developer
from intern import Intern
from file_manager import save_employees, load_employees
from statistics import statistics

employees = []

while True:

    show_menu()

    choice = input("Enter Choice: ")

    if choice == "1":
        print("\nSelect Employee Type")
        print("1. Manager")
        print("2. Developer")
        print("3. Intern")

        employee_type = input("Enter choice: ")

        if employee_type == "1":
            name = input("Name: ")
            department = input("Department: ")
            experience = int(input("Experience: "))
            basic_salary = int(input("Basic Salary: "))
            bonus = int(input("Bonus: "))
            manager = Manager(name, department, experience, basic_salary, bonus)
            employees.append(manager)
            print("Employee added successfully!")
        elif employee_type == "2":
            name = input("Name: ")
            department = input("Department: ")
            experience = int(input("Experience: "))
            basic_salary = int(input("Basic Salary: "))
            language = input("Programming Language: ")
            developer = Developer(name, department, experience, basic_salary, language)
            employees.append(developer)
            print("Employee added successfully!")
        elif employee_type == "3":
            name = input("Name: ")
            department = input("Department: ")
            experience = int(input("Experience: "))
            basic_salary = int(input("Basic Salary: "))
            duration = int(input("Internship Duration: "))
            intern = Intern(name, department, experience, basic_salary, duration)
            employees.append(intern)
            print("Employee added successfully!")
        else:
            print("Invalid input!")
    elif choice == "2":
        if len(employees) == 0:
            print("Empty!")
        else:
            for employee in employees:
                employee.show_details()
    elif choice == "3":
        employee_id = int(input("Enter Employee ID: "))
        found = False
        for employee in employees:
            if employee.get_employee_id() == employee_id:
                employee.show_details()
                found = True
                break
        if not found:
            print("Employee not found!")
    elif choice == "4":
        employee_id = int(input("Enter Employee ID: "))
        for employee in employees:
            if employee.get_employee_id() == employee_id:
                employee.name = input("Enter New Name: ")
                employee.department = input("Enter New Department: ")
                employee.experience = int(input("Enter New Experience: "))
                salary = int(input("Enter New Basic salary: "))
                employee.set_salary(salary)
                if employee.__class__.__name__ == "Manager":
                    employee.bonus = int(input("Enter New Bonus: "))
                elif employee.__class__.__name__ == "Developer":
                    employee.language = input("Enter New Programing Language: ")
                elif employee.__class__.__name__ == "Intern":
                    employee.duration = int(input("Enter New Intership Duration: "))
                print("Employee updated successfully!")
    elif choice == "5":
        employee_id = int(input("Enter Employee ID: "))
        found = False
        for employee in employees:
            if employee.get_employee_id() == employee_id:
                employees.remove(employee)
                print("Employee deleted successfully!")
                found = True
                break
        if not found:
            print("Employee not found!")
    elif choice == "6":
        if len(employees) == 0:
            print("Empty!")
        else:
            for employee in employees:
                print("Name:", employee.name)
                print("Salary:",employee.calculate_salary())    
    elif choice == "7":
       statistics(employees)

    elif choice == "8":
        save_employees(employees)

    elif choice == "9":
        employees = load_employees()                    
    elif choice == "10":
        print("Thank you!")
        break
    else:
        print("Invalid input!")
