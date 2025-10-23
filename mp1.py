students = []
def add_student(name, grade):
    for student in students:
        if student[0] == name:
            print(f"⚠️ Student '{name}' already exists!")
            return
    students.append([name, grade])
    print(f"✅ Student '{name}' with grade '{grade}' added successfully!")

def update_grade(name, new_grade):
    for student in students:
        if student[0] == name:
            student[1] = new_grade
            print(f"✏️ Grade for '{name}' updated to '{new_grade}'")
            return
    print(f"⚠️ Student '{name}' not found!")


def remove_student(name):
    global students
    original_count = len(students)
    students = [student for student in students if student[0] != name]
    if len(students) < original_count:
        print(f"🗑️ Student '{name}' removed successfully!")
    else:
        print(f"⚠️ Student '{name}' not found!")

def display_students():
    if not students:
        print("\n📂 No students found!")
    else:
        print("\n📚 Student List:")
        for student in students:
            print(f" - {student[0]}: {student[1]}")

while True:
    print("\n========== STUDENT GRADE TRACKER ==========")
    print("1 Add Student")
    print("2 Update Grade")
    print("3 Remove Student")
    print("4 Display All Students")
    print("5 Exit")
    print("===========================================")

    try:
        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
            name = input("Enter student name: ").strip()
            grade = input("Enter grade: ").strip()
            add_student(name, grade)

        elif choice == 2:
            name = input("Enter student name to update: ").strip()
            new_grade = input("Enter new grade: ").strip()
            update_grade(name, new_grade)

        elif choice == 3:
            name = input("Enter student name to remove: ").strip()
            remove_student(name)

        elif choice == 4:
            display_students()

        elif choice == 5:
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please select from 1 to 5.")

    except ValueError:
        print("⚠️ Please enter a valid number!")
