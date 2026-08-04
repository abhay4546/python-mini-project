import os

class Student:
    def __init__(self, roll, name, course):
        self.roll = roll
        self.name = name
        self.course = course

    def __str__(self):
        return f"{self.roll},{self.name},{self.course}"


class StudentManagement:
    FILE_NAME = "students.txt"

    def add_student(self):
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        course = input("Enter Course: ")

        student = Student(roll, name, course)

        with open(self.FILE_NAME, "a") as file:
            file.write(str(student) + "\n")

        print("\nStudent Added Successfully!\n")

    def view_students(self):
        if not os.path.exists(self.FILE_NAME):
            print("\nNo student records found.\n")
            return

        print("\n----- Student Records -----")

        with open(self.FILE_NAME, "r") as file:
            for line in file:
                roll, name, course = line.strip().split(",")
                print(f"Roll: {roll}")
                print(f"Name: {name}")
                print(f"Course: {course}")
                print("------------------------")

    def search_student(self):
        roll = input("Enter Roll Number to Search: ")

        found = False

        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                for line in file:
                    r, name, course = line.strip().split(",")

                    if r == roll:
                        print("\nStudent Found")
                        print("Roll:", r)
                        print("Name:", name)
                        print("Course:", course)
                        found = True
                        break

        if not found:
            print("Student Not Found.")

    def delete_student(self):
        roll = input("Enter Roll Number to Delete: ")

        if not os.path.exists(self.FILE_NAME):
            print("No records found.")
            return

        students = []
        found = False

        with open(self.FILE_NAME, "r") as file:
            for line in file:
                r, name, course = line.strip().split(",")

                if r != roll:
                    students.append(line)
                else:
                    found = True

        with open(self.FILE_NAME, "w") as file:
            file.writelines(students)

        if found:
            print("Student Deleted Successfully.")
        else:
            print("Student Not Found.")


def menu():
    sms = StudentManagement()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            sms.add_student()

        elif choice == "2":
            sms.view_students()

        elif choice == "3":
            sms.search_student()

        elif choice == "4":
            sms.delete_student()

        elif choice == "5":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


menu()