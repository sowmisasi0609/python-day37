marks = (85, 92, 78, 88, 95)

print("🎓 Student Marks:", marks)

total_marks = sum(marks)
highest_marks = max(marks)
lowest_marks = min(marks)
average_marks = total_marks / len(marks)

print("\n📊 Marks Analysis:")
print(f"Total Marks: {total_marks}")
print(f"Highest Marks: {highest_marks}")
print(f"Lowest Marks: {lowest_marks}")
print(f"Average Marks: {average_marks:.2f}")

marks_list = list(marks)
print("\n Converting tuple to list for modification...")
print("Marks List (Before Update):", marks_list)

marks_list[2] = 89
print("Marks List (After Update):", marks_list)

marks = tuple(marks_list)
print("\n✅ Marks Tuple (After Conversion Back):", marks)
