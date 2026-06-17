# Store student data
students = {}

# Input data for 5 students
for i in range(5):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks

# Find topper
topper = max(students, key=students.get)
top_marks = students[topper]

# Calculate class average
average = sum(students.values()) / len(students)

# Function to assign grade
def get_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    elif marks >= 50:
        return 'C'
    else:
        return 'F'

# Print results
print("\n--- Student Report ---")
for name, marks in students.items():
    print(f"{name}: {marks} -> Grade {get_grade(marks)}")

print("\nTopper:", topper, "with", top_marks, "marks")
print("Class Average:", round(average, 2))