def statistics(employees):

    total = len(employees)

    managers = 0
    developers = 0
    interns = 0

    total_salary = 0

    for employee in employees:

        total_salary += employee.calculate_salary()

        if employee.__class__.__name__ == "Manager":
            managers += 1

        elif employee.__class__.__name__ == "Developer":
            developers += 1

        elif employee.__class__.__name__ == "Intern":
            interns += 1

    print("\n===== Statistics =====")
    print("Total Employees :", total)
    print("Managers :", managers)
    print("Developers :", developers)
    print("Interns :", interns)
    print("Total Salary :", total_salary)

    if total != 0:
        print("Average Salary :", total_salary / total)