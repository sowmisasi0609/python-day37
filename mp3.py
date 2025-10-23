students = ("Abi", "Banu", "Charu", "Divya")
grades = (65, 98, 88, 80)

print("📚 Student Grades:")
for i in range(len(students)):
    print(f"{students[i]}: {grades[i]}")

print("\n📊 Statistics:")
print(f"Highest Grade: {max(grades)}")
print(f"Lowest Grade: {min(grades)}")
print(f"Average Grade: {sum(grades) / len(grades):.2f}")

student_name = input("\nEnter student name to view grade: ").strip()

if student_name in students:
    index = students.index(student_name)
    print(f"{student_name}'s Grade: {grades[index]}")
else:
    print(" Student not found!")
