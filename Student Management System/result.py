def show_result(student):
    print("\n-------RESULT-------")
    print("Name     :", student.name)
    print("Roll No  :", student.get_roll_no())
    print("\nMarks:")
    for i, mark in enumerate(student.marks, start=1):
        print(f"Subject {i} : {mark}")

    print("\nTotal     :", student.calculate_total())
    print("Average   :", student.calculate_average())
    print("Grade     :", student.calculate_grade())
    if student.calculate_grade() == "Fail":
        print("Result    : FAIL")
    else:
        print("Result    : PASS")
    print("----------------------\n")
