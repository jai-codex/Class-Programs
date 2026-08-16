def show_statistics(students):
    if len(students) == 0:
        print("No students available!")
        return
    total_students = len(students)

    total_average = 0
    passed = 0
    failed = 0

    highest_student = students[0]

    for student in students:
        total_average += student.calculate_average()

        if student.calculate_grade() == "Fail":
            failed += 1
        else:
            passed += 1

        if student.calculate_average() > highest_student.calculate_average():
            highest_student = student

    class_average = total_average / total_students

    print("\n==== STUDENT STATISTICS ====")
    print("Total Students :", total_students)
    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Class Average  :", round(class_average, 2))
    print("\nHighest Scoring Student")
    print("Name     :", highest_student.name)
    print("Roll No  :", highest_student.get_roll_no())
    print("Average  :", round(highest_student.calculate_average(), 2))
    print("Grade    :", highest_student.calculate_grade())
