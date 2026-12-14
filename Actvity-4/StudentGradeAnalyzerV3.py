
# STUDENT GRADE ANALYZER - VERSION 3

# PART A: Store the student records.
raw_records = [
    "Ana,88,92,90",
    "Ben,70,72,74",
    "Cara,95,91,94",
    "Dan,78,80,76",
    "Ella,85,89,87",

    # Invalid records for testing
    "Fred,90,85",
    "Gina",
    "Henry,90,eighty,85",
    "Ivy,"
]

# Set the passing average.
PASSING_GRADE = 75

# Create an empty dictionary and skipped records list.
student_scores = {}
skipped_records = []

# Parse and organize the records.
for record in raw_records:
    fields = record.split(",")

    # Check if the record has exactly four fields.
    if len(fields) != 4:
        skipped_records.append(record)
        continue

    # Get the student's name.
    name = fields[0].strip()

    # Convert score strings into integers.
    try:
        scores = [int(score.strip()) for score in fields[1:]]

    except ValueError:
        skipped_records.append(record)
        continue

    # Store the name and scores in the dictionary.
    student_scores[name] = scores


# PART B: Display organized student records.
print("=" * 60)
print("ORGANIZED STUDENT RECORDS")
print("=" * 60)

for name, scores in sorted(student_scores.items()):
    print(f"{name}: {scores}")



ranking = []

passed_count = 0
failed_count = 0
sum_of_averages = 0

for name, scores in student_scores.items():

    
    if not scores:
        continue

    total = sum(scores)
    average = total / len(scores)
    highest_score = max(scores)
    lowest_score = min(scores)


    if average >= PASSING_GRADE:
        remark = "Passed"
        passed_count += 1
    else:
        remark = "Failed"
        failed_count += 1

    
    sum_of_averages += average

    
    ranking.append(
        (average, name, highest_score, lowest_score, remark)
    )


ranking.sort(key=lambda item: item[0], reverse=True)

print("\n" + "=" * 60)
print("STUDENT GRADE REPORT")
print("=" * 60)
print("Rank  Name       Average  Highest  Lowest  Remark")

for rank, data in enumerate(ranking, start=1):
    average, name, highest, lowest, remark = data

    print(
        f"{rank:<5} {name:<10} {average:<8.2f} "
        f"{highest:<8} {lowest:<7} {remark}"
    )



student_count = len(ranking)

class_average = (
    sum_of_averages / student_count
    if student_count > 0 else 0
)


if student_count > 0:
    highest_avg, highest_name, _, _, _ = ranking[0]
    lowest_avg, lowest_name, _, _, _ = ranking[-1]
else:
    highest_name, highest_avg = "N/A", 0.00
    lowest_name, lowest_avg = "N/A", 0.00

print("\n" + "=" * 60)
print("CLASS SUMMARY")
print("=" * 60)

print(f"Number of Students: {student_count}")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")
print(f"Class Average: {class_average:.2f}")
print(f"Highest: {highest_name} - {highest_avg:.2f}")
print(f"Lowest: {lowest_name} - {lowest_avg:.2f}")



print("\n" + "=" * 60)
print("INVALID RECORDS")
print("=" * 60)

for record in skipped_records:
    print(f"Skipped invalid record: {record}")

print("=" * 60)
