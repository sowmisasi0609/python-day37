students = []

def add_student(name):
    students.append(name)
    print(f"✅ Student '{name}' added successfully!")

def remove_student(name):
    if name in students:
        students.remove(name)
        print(f"🗑️ Student '{name}' removed successfully!")
    else:
        print("⚠️ Student not found!")

def update_student(old_name, new_name):
    if old_name in students:
        index = students.index(old_name)
        students[index] = new_name
        print(f"✏️ Student name updated from '{old_name}' to '{new_name}'")
    else:
        print("⚠️ Student not found!")

def show_students():
    if not students:
        print("📂 No students found!")
    else:
        print(f"👩‍🎓 Student List: {students}")

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1 Add Student")
    print("2 Remove Student")
    print("3 Update Student Name")
    print("4 Show All Students")
    print("5 Exit")
    print("===============================================")

    try:
        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
            name = input("Enter Student Name: ").strip()
            add_student(name)

        elif choice == 2:
            name = input("Enter Student Name to Remove: ").strip()
            remove_student(name)

        elif choice == 3:
            old_name = input("Enter Existing Student Name: ").strip()
            new_name = input("Enter New Student Name: ").strip()
            update_student(old_name, new_name)

        elif choice == 4:
            show_students()

        elif choice == 5:
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please enter a number between 1 and 5.")

    except ValueError:
        print("⚠️ Please enter a valid number!")
