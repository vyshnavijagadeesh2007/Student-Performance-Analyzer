# Student Performance Analyzer

print("===== Student Performance Analyzer =====")

name = input("Enter student name: ")

print("Welcome,", name)

subjects = ["Python", "Maths", "AI", "DBMS", "Computer Science"]

marks = []

for subject in subjects:
    mark = float(input(f"Enter marks in {subject}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(subjects)

# Grade calculation
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Pass or Fail
if all(mark >= 40 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Display results
print("\n===== Student Results =====")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average Marks:", round(average, 2))
print("Grade:", grade)
print("Result:", result)