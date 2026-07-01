# ==========================================
# Student Information Collector Pro
# Author: Aliza Maryam
# Language: Python
# ==========================================

students = []


def add_student():
    print("\n--- Add Student ---")

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    age = input("Enter Age: ")
    department = input("Enter Department: ")

    student = {
        "Name": name,
        "Roll Number": roll,
        "Age": age,
        "Department": department
    }

    students.append(student)
    print("\nStudent added successfully!\n")


def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.\n")
        return

    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")
        print(f"Name        : {student['Name']}")
        print(f"Roll Number : {student['Roll Number']}")
        print(f"Age         : {student['Age']}")
        print(f"Department  : {student['Department']}")


def search_student():
    roll = input("\nEnter Roll Number to search: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Found!")
            print(student)
            return

    print("Student not found.\n")


def main():
    while True:
        print("\n========== Student Information Collector Pro ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            print("\nThank you for using Student Information Collector Pro!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()