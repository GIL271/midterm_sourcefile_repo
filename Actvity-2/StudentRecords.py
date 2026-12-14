
raw_records = [
    "Mia,91,87,93",
    "Leo,68,74,72",
    "Nina,96,94,98",
    "Owen,79,83,77",
    "Paolo,85,88,90",
    "Quinn,92,89",
    "Rosa",
    "Sam,88,abc,91",
    "Tina,",
]

MINIMUM_GRADE = 75
student_data = {}
invalid_entries = []

for entry in raw_records:
    details = entry.split(",")

    if len(details) != 4:
        invalid_entries.append(entry)
        continue

    student_name = details[0].strip()

    try:
        grades = [
            int(details[1]),
            int(details[2]),
            int(details[3])
        ]
    except ValueError:
        invalid_entries.append(entry)
        continue

    student_data[student_name] = grades

print("ORGANIZED STUDENT RECORDS")

for student_name in sorted(student_data.keys()):
    print(f"{student_name}: {student_data[student_name]}")

student_ranking = []
total_passed = 0
total_failed = 0
class_total_average = 0

for student_name, grades in student_data.items():

    if not grades:
        continue

    total = sum(grades)
    average = total / len(grades)
    highest = max(grades)
    lowest = min(grades)

    if average >= MINIMUM_GRADE:
        result = "Passed"
        total_passed += 1
    else:
        result = "Failed"
        total_failed += 1

    class_total_average += average

    student_ranking.append(
        (average, student_name, highest, lowest, result)
    )

student_ranking.sort(reverse=True)

print("\nSTUDENT GRADE REPORT")
print("Rank  Name       Average  Highest  Lowest  Remark")

for position, record in enumerate(student_ranking, start=1):
    average, name, highest, lowest, remark = record

    print(
        f"{position:<5} {name:<10} {average:.2f}    "
        f"{highest:<7} {lowest:<7} {remark}"
    )

number_of_students = len(student_ranking)

class_average = (
    class_total_average / number_of_students
    if number_of_students > 0 else 0
)

if number_of_students > 0:
    top_average, top_student, _, _, _ = student_ranking[0]
    bottom_average, bottom_student, _, _, _ = student_ranking[-1]
else:
    top_student, top_average = "N/A", 0.00
    bottom_student, bottom_average = "N/A", 0.00

print("\nCLASS SUMMARY")
print(f"Number of Students: {number_of_students}")
print(f"Passed: {total_passed}")
print(f"Failed: {total_failed}")
print(f"Class Average: {class_average:.2f}")
print(f"Highest: {top_student} - {top_average:.2f}")
print(f"Lowest: {bottom_student} - {bottom_average:.2f}")

print("\n")

for invalid_record in invalid_entries:
    print(f"Skipped invalid record: {invalid_record}")
