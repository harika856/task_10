students = {}  # Dictionary → ID mapped to details
failed_students = set()  # Set → To store IDs of failed students


def add_student(student_id, name, m1, m2, m3):
    if student_id in students:
        print("student ID already exists:", student_id)
        return

    students[student_id] = {"name": name, "m1": m1, "m2": m2, "m3": m3}
    total = m1 + m2 + m3
    if total < 180:
        failed_students.add(student_id)
    print("student added successfully.")


def remove_student(student_id):
    if student_id in students:
        students.pop(student_id)
        failed_students.discard(student_id)
        print("student removed successfully.")
    else:
        print("student ID not found.")


def update_student(student_id, name, m1, m2, m3):
    if student_id in students:
        students[student_id] = {"name": name, "m1": m1, "m2": m2, "m3": m3}
        total = m1 + m2 + m3
        if total < 120:
            failed_students.add(student_id)
        else:
            failed_students.discard(student_id)
        print("student updated successfully.")
    else:
        print("student ID not found.")


def search_student(student_id):
    if student_id in students:
        stu = students[student_id]
        print("\nstudent Found:")
        print("ID:", student_id)
        print("Name:", stu["name"])
        print("Marks:", stu["m1"], stu["m2"], stu["m3"])
        print("total:", stu["m1"] + stu["m2"] + stu["m3"])
    else:
        print("student ID not found.")


def display_students():
    if not students:
        print("no student records available.")
        return
    print("\n--- all student records ---")
    for sid, stu in students.items():
        print(f"ID: {sid}, Name: {stu['name']}, Marks: {stu['m1']}, {stu['m2']}, {stu['m3']}")


def show_failed_students():
    print("\nfailed students:", failed_students)


while True:
    print("\n--- student management system ---")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Update Student")
    print("4. Search Student")
    print("5. Display All Students")
    print("6. Show Failed Students (Set Example)")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sid = input("Enter student ID: ")
        name = input("Enter student name: ")
        m1 = int(input("Enter marks in Sub1: "))
        m2 = int(input("Enter marks in Sub2: "))
        m3 = int(input("Enter marks in Sub3: "))
        add_student(sid, name, m1, m2, m3)

    elif choice == "2":
        sid = input("Enter student ID to remove: ")
        remove_student(sid)

    elif choice == "3":
        sid = input("Enter student ID to update: ")
        name = input("Enter new name: ")
        m1 = int(input("Enter marks in Sub1: "))
        m2 = int(input("Enter marks in Sub2: "))
        m3 = int(input("Enter marks in Sub3: "))
        update_student(sid, name, m1, m2, m3)

    elif choice == "4":
        sid = input("Enter student ID to search: ")
        search_student(sid)

    elif choice == "5":
        display_students()

    elif choice == "6":
        show_failed_students()

    elif choice == "7":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")