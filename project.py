
students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = float(input("Enter marks: "))

    student = [name, roll, marks]
    students.append(student)

    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students found")
    else:
        for student in students:
            print("Name:", student[0])
            print("Roll number:", student[1])
            print("Marks:", student[2])
            print("----------------")


def search_student():
    roll = input("Enter roll number to search: ")

    found = False

    for student in students:
        if student[1] == roll:
            print("Student found!")
            print("Name:", student[0])
            print("Roll number:", student[1])
            print("Marks:", student[2])
            found = True
            break

    if found == False:
        print("Student not found")


def calculate_average():
    if len(students) == 0:
        print("No students found")
    else:
        total = 0

        for student in students:
            total = total + student[2]

        avg = total / len(students)

        print("Average marks of all students:", avg)


def main():
    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. View all Students")
        print("3. Search Student by roll number")
        print("4. Calculate Average Marks")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            calculate_average()

        elif choice == 5:
            print("Exiting Student Management System")
            break

        else:
            print("Invalid choice")

main()