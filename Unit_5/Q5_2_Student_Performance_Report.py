
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 5
# Question Number: 5.2
# Program: Student Performance Report with Three Charts

import pandas as pd
import matplotlib.pyplot as plt
import os

script_folder = os.path.dirname(os.path.abspath(__file__))

# Student data
student_data = {
    "Student": ["Aman", "Rahul", "Priya", "Neha", "Rohan"],
    "Python": [85, 78, 92, 88, 70],
    "Maths": [80, 75, 95, 82, 72],
    "Science": [90, 80, 88, 91, 75]
}

# Create DataFrame
students = pd.DataFrame(student_data)

# Calculate total and percentage
subjects = ["Python", "Maths", "Science"]

students["Total"] = students[subjects].sum(axis=1)
students["Percentage"] = students[subjects].mean(axis=1)

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


students["Grade"] = students["Percentage"].apply(
    calculate_grade
)

print("STUDENT PERFORMANCE REPORT")
print(students)

# Display topper
topper = students.loc[students["Total"].idxmax()]

print("\nTopper:", topper["Student"])
print("Topper Total Marks:", topper["Total"])

# Subject-wise average
subject_average = students[subjects].mean()

print("\nSubject-wise Average Marks:")
print(subject_average)

# Chart 1: Student-wise total marks
plt.figure(figsize=(8, 5))
plt.bar(students["Student"], students["Total"])
plt.title("Student-wise Total Marks")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.tight_layout()

plt.savefig(
    os.path.join(script_folder, "student_total_marks.png")
)
plt.show()

# Chart 2: Grade distribution
grade_count = students["Grade"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Grade Distribution")
plt.tight_layout()

plt.savefig(
    os.path.join(script_folder, "grade_distribution.png")
)
plt.show()

# Chart 3: Subject-wise average marks
plt.figure(figsize=(8, 5))
plt.plot(
    subject_average.index,
    subject_average.values,
    marker="o"
)
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(script_folder, "subject_average.png")
)
plt.show()

# Save student report
report_path = os.path.join(
    script_folder, "student_performance_report.csv"
)

students.to_csv(report_path, index=False)

print("\nAll three charts generated successfully.")
print("Student report saved successfully.")
