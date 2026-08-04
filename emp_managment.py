import os

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def __str__(self):
        return f"{self.emp_id},{self.name},{self.department},{self.salary}"


class EmployeeManagement:
    FILE_NAME = "employees.txt"

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = input("Enter Salary: ")

        employee = Employee(emp_id, name, department, salary)

        with open(self.FILE_NAME, "a") as file:
            file.write(str(employee) + "\n")

        print("\nEmployee Added Successfully!")

    def view_employees(self):
        if not os.path.exists(self.FILE_NAME):
            print("\nNo Employee Records Found.")
            return

        print("\n========== Employee Records ==========")

        with open(self.FILE_NAME, "r") as file:
            for line in file:
                emp_id, name, department, salary = line.strip().split(",")

                print(f"Employee ID : {emp_id}")
                print(f"Name        : {name}")
                print(f"Department  : {department}")
                print(f"Salary      : {salary}")
                print("--------------------------------------")

    def search_employee(self):
        emp_id = input("Enter Employee ID to Search: ")

        found = False

        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                for line in file:
                    e_id, name, department, salary = line.strip().split(",")

                    if e_id == emp_id:
                        print("\nEmployee Found")
                        print("Employee ID :", e_id)
                        print("Name        :", name)
                        print("Department  :", department)
                        print("Salary      :", salary)
                        found = True
                        break

        if not found:
            print("Employee Not Found.")

    def update_employee(self):
        emp_id = input("Enter Employee ID to Update: ")

        if not os.path.exists(self.FILE_NAME):
            print("No Employee Records.")
            return

        updated_records = []
        found = False

        with open(self.FILE_NAME, "r") as file:
            for line in file:
                e_id, name, department, salary = line.strip().split(",")

                if e_id == emp_id:
                    print("\nEnter New Details")
                    name = input("New Name: ")
                    department = input("New Department: ")
                    salary = input("New Salary: ")
                    found = True

                updated_records.append(f"{e_id},{name},{department},{salary}\n")

        with open(self.FILE_NAME, "w") as file:
            file.writelines(updated_records)

        if found:
            print("Employee Updated Successfully!")
        else:
            print("Employee Not Found.")

    def delete_employee(self):
        emp_id = input("Enter Employee ID to Delete: ")

        if not os.path.exists(self.FILE_NAME):
            print("No Employee Records.")
            return

        records = []
        found = False

        with open(self.FILE_NAME, "r") as file:
            for line in file:
                e_id, name, department, salary = line.strip().split(",")

                if e_id != emp_id:
                    records.append(line)
                else:
                    found = True

        with open(self.FILE_NAME, "w") as file:
            file.writelines(records)

        if found:
            print("Employee Deleted Successfully!")
        else:
            print("Employee Not Found.")


def menu():
    system = EmployeeManagement()

    while True:
        print("\n=========== Employee Management System ===========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            system.add_employee()

        elif choice == "2":
            system.view_employees()

        elif choice == "3":
            system.search_employee()

        elif choice == "4":
            system.update_employee()

        elif choice == "5":
            system.delete_employee()

        elif choice == "6":
            print("\nThank You!")
            break

        else:
            print("Invalid Choice. Try Again.")


if __name__ == "__main__":
    menu()