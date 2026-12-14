
# STUDENT GRADE ANALYZER - VERSION 2
# File Handling and Student Records System


# PART A: Load and validate student records
def load_students(filename):
    students = []

    try:
        with open(filename, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):
                record = line.strip()

                # Skip blank lines
                if not record:
                    continue

                fields = record.split(",")

                # Check if the record has exactly 3 fields
                if len(fields) != 3:
                    print(f"Skipped invalid record: {record}")
                    continue

                student_id = fields[0].strip()
                name = fields[1].strip()

                # Validate student number and name
                if not student_id or not name:
                    print(f"Skipped invalid record: {record}")
                    continue

                try:
                    grade = float(fields[2].strip())

                except ValueError:
                    print(f"Skipped invalid grade: {record}")
                    continue

                # Accept grades only from 0 to 100
                if not 0 <= grade <= 100:
                    print(f"Skipped out-of-range grade: {record}")
                    continue

                # Store valid student records
                students.append({
                    "student_id": student_id,
                    "name": name,
                    "grade": grade
                })

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")

    except OSError as error:
        print(f"Unable to read file: {error}")

    return students


# PART B: Classify student grades
def classify_grade(grade):

    if grade >= 90:
        return "Excellent", "Passed"

    elif grade >= 85:
        return "Very Good", "Passed"

    elif grade >= 80:
        return "Good", "Passed"

    elif grade >= 75:
        return "Satisfactory", "Passed"

    else:
        return "Needs Improvement", "Failed"


# PART C: Calculate class statistics
def calculate_statistics(students):

    student_count = len(students)

    total_grades = 0
    passed_count = 0
    failed_count = 0

    highest_student = None
    lowest_student = None

    if student_count == 0:
        return {
            "student_count": 0,
            "class_average": 0,
            "passed_count": 0,
            "failed_count": 0,
            "highest_student": None,
            "lowest_student": None
        }

    for student in students:

        grade = student["grade"]

        total_grades += grade

        classification, status = classify_grade(grade)

        if status == "Passed":
            passed_count += 1
        else:
            failed_count += 1

        if highest_student is None or grade > highest_student["grade"]:
            highest_student = student

        if lowest_student is None or grade < lowest_student["grade"]:
            lowest_student = student

    class_average = total_grades / student_count

    return {
        "student_count": student_count,
        "class_average": class_average,
        "passed_count": passed_count,
        "failed_count": failed_count,
        "highest_student": highest_student,
        "lowest_student": lowest_student
    }


# PART D: Display all student records
def display_students(students):

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 105)
    print("STUDENT GRADE RECORDS")
    print("=" * 105)

    print(
        f"{'Student No.':<15}"
        f"{'Student Name':<23}"
        f"{'Grade':>9}"
        f"{'Classification':<24}"
        f"{'Status':<10}"
    )

    print("-" * 105)

    for student in students:

        student_id = student["student_id"]
        name = student["name"]
        grade = student["grade"]

        classification, status = classify_grade(grade)

        # Shorten long names for table display
        display_name = name[:20] + "..." if len(name) > 23 else name

        print(
            f"{student_id:<15}"
            f"{display_name:<23}"
            f"{grade:>9.2f}"
            f"{classification:<24}"
            f"{status:<10}"
        )

    print("=" * 105)


# PART C: Display class statistics
def display_statistics(statistics):

    print("\n" + "=" * 45)
    print("CLASS STATISTICS")
    print("=" * 45)

    print(f"Number of students: {statistics['student_count']}")
    print(f"Class average: {statistics['class_average']:.2f}")
    print(f"Passed: {statistics['passed_count']}")
    print(f"Failed: {statistics['failed_count']}")

    highest = statistics["highest_student"]
    lowest = statistics["lowest_student"]

    if highest is not None:
        print(
            f"Highest: {highest['name']} - "
            f"{highest['grade']:.2f}"
        )
    else:
        print("Highest: N/A")

    if lowest is not None:
        print(
            f"Lowest: {lowest['name']} - "
            f"{lowest['grade']:.2f}"
        )
    else:
        print("Lowest: N/A")

    print("=" * 45)


# PART E: Search for a student
def search_student(students, keyword):

    results = []

    keyword = keyword.strip().lower()

    for student in students:

        student_id = student["student_id"].lower()
        name = student["name"].lower()

        if keyword in student_id or keyword in name:
            results.append(student)

    return results


# PART F: Save the student report
def save_report(students, statistics, filename):

    try:
        with open(filename, "w", encoding="utf-8") as report:

            report.write("STUDENT GRADE ANALYZER REPORT\n")
            report.write("=" * 50 + "\n\n")

            report.write("STUDENT RESULTS\n")
            report.write("-" * 50 + "\n")

            for student in students:

                student_id = student["student_id"]
                name = student["name"]
                grade = student["grade"]

                classification, status = classify_grade(grade)

                report.write(f"Student Number: {student_id}\n")
                report.write(f"Student Name: {name}\n")
                report.write(f"Final Grade: {grade:.2f}\n")
                report.write(f"Classification: {classification}\n")
                report.write(f"Status: {status}\n")
                report.write("-" * 50 + "\n")

            report.write("\nCLASS STATISTICS\n")
            report.write("-" * 50 + "\n")

            report.write(
                f"Number of students: {statistics['student_count']}\n"
            )

            report.write(
                f"Class average: {statistics['class_average']:.2f}\n"
            )

            report.write(
                f"Passed: {statistics['passed_count']}\n"
            )

            report.write(
                f"Failed: {statistics['failed_count']}\n"
            )

            highest = statistics["highest_student"]
            lowest = statistics["lowest_student"]

            if highest is not None:
                report.write(
                    f"Highest: {highest['name']} - "
                    f"{highest['grade']:.2f}\n"
                )
            else:
                report.write("Highest: N/A\n")

            if lowest is not None:
                report.write(
                    f"Lowest: {lowest['name']} - "
                    f"{lowest['grade']:.2f}\n"
                )
            else:
                report.write("Lowest: N/A\n")

        print(f"\nReport successfully saved as {filename}.")

    except OSError as error:
        print(f"Unable to save report: {error}")


# PART G: Main menu
def main():

    students = load_students("grades.txt")

    if not students:
        print("\nNo valid student data was loaded.")
        print("Please check your grades.txt file.")

    while True:

        print("\n" + "=" * 40)
        print("STUDENT GRADE ANALYZER")
        print("=" * 40)

        print("[1] Display all students")
        print("[2] Display class statistics")
        print("[3] Search for a student")
        print("[4] Save report")
        print("[5] Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_students(students)

        elif choice == "2":
            statistics = calculate_statistics(students)
            display_statistics(statistics)

        elif choice == "3":

            keyword = input("Enter student name or number: ")

            matches = search_student(students, keyword)

            if matches:
                print("\nSEARCH RESULTS")
                display_students(matches)
            else:
                print("\nNo matching student found.")

        elif choice == "4":

            statistics = calculate_statistics(students)

            save_report(
                students,
                statistics,
                "grade_report.txt"
            )

        elif choice == "5":
            print("\nThank you for using Student Grade Analyzer!")
            print("Program terminated.")
            break

        else:
            print("\nInvalid choice. Please select from 1 to 5.")
            continue


# Execute the program
if __name__ == "__main__":
    main()
