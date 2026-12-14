print("=" * 55)
print("          STUDENT GRADE ANALYZER")
print("=" * 55)

num_students = int(input(" Enter total number of students: "))
print()

student_scores = []
for i in range(num_students):
    score = float(input(f" Enter score for Student {i + 1}: "))
    student_scores.append(score)

total_score = 0
pass_count = 0
fail_count = 0
highest_score = max(student_scores)
lowest_score = min(student_scores)

print("\n" + "=" * 55)
print("               ALL STUDENT SCORES")
print("=" * 55)

for student_number, score in enumerate(student_scores, 1):
    print(f"   Student {student_number} : {score:.2f}")

print("\n" + "=" * 55)
print("           GRADING RESULT & STATUS")
print("=" * 55)

for student_number, score in enumerate(student_scores, 1):
    total_score += score

    if 90 <= score <= 100:
        remark = "Excellent"
        status = "Passed"
        pass_count += 1
    elif 80 <= score <= 89:
        remark = "Very Good"
        status = "Passed"
        pass_count += 1
    elif 75 <= score <= 79:
        remark = "Good"
        status = "Passed"
        pass_count += 1
    else:
        remark = "Failed"
        status = "Failed"
        fail_count += 1

    print(f" Student {student_number} | Score: {score:5.2f} | {remark:10s} | {status}")


print("\n" + "=" * 55)
print("              GRADE SUMMARY REPORT")
print("=" * 55)
print(f" d. Total Score         : {total_score:.2f}")
print(f" e. Average Score       : {average_score:.2f}")
print(f" f. Highest Score       : {highest_score:.2f}")
print(f" g. Lowest Score        : {lowest_score:.2f}")
print(f" h. Number Who Passed    : {pass_count} student(s)")
print(f" i. Number Who Failed    : {fail_count} student(s)")
print("=" * 55)
