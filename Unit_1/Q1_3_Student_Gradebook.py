
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 1
# Question Number: 1.3
# Program: Immutable Student Gradebook Analytics

# Accept number of students
n = int(input("Enter number of students: "))

students = []

# Accept student details
for i in range(n):
    print("\nEnter details of student", i + 1)

    roll_no = input("Enter roll number: ")
    name = input("Enter student name: ")

    marks = []

    for j in range(4):
        mark = float(input("Enter marks for subject " + str(j + 1) + ": "))
        marks.append(mark)

    # Store student information as a nested tuple
    student = (roll_no, name, tuple(marks))
    students.append(student)

# Convert list into tuple
students = tuple(students)

print("\n----- STUDENT GRADEBOOK -----")

results = []
subject_totals = [0, 0, 0, 0]
passed_students = 0

# Calculate student results
for student in students:

    roll_no, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    # Check whether student passed all subjects
    if all(mark >= 40 for mark in marks):
        passed_students += 1

    # Calculate subject totals
    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, total, percentage, grade))

    print("\nRoll Number:", roll_no)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", format(percentage, ".2f"), "%")
    print("Grade:", grade)

# Find topper and lowest scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n----- CLASS PERFORMANCE -----")

print("Class Topper:", topper[0])
print("Topper Percentage:", format(topper[2], ".2f"), "%")

print("Lowest Scorer:", lowest[0])
print("Lowest Percentage:", format(lowest[2], ".2f"), "%")

# Subject-wise averages
print("\n----- SUBJECT-WISE AVERAGES -----")

for i in range(4):
    average = subject_totals[i] / n
    print("Subject", i + 1, "Average:", format(average, ".2f"))

# Students passing all subjects
print("\nStudents passing all subjects:", passed_students)

# Rank students according to percentage
ranked_students = sorted(
    results,
    key=lambda x: x[2],
    reverse=True
)

ranked_tuple = tuple(student[0] for student in ranked_students)

print("\n----- STUDENT RANKING -----")

for i, student in enumerate(ranked_students, start=1):
    print(i, student[0], "-", format(student[2], ".2f"), "%")

print("\nRanked Tuple:", ranked_tuple)
