
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 3
# Question Number: 3.2
# Program: Employee and Payroll Management System

class Employee:
    def __init__(self, employee_id, name, basic_salary):
        self.employee_id = employee_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

    def display_details(self):
        print("\nEmployee ID:", self.employee_id)
        print("Employee Name:", self.name)
        print("Basic Salary:", self.basic_salary)


class PermanentEmployee(Employee):
    def calculate_salary(self):
        hra = self.basic_salary * 0.20
        da = self.basic_salary * 0.10
        pf = self.basic_salary * 0.12

        return self.basic_salary + hra + da - pf


class ContractEmployee(Employee):
    def __init__(self, employee_id, name, basic_salary, working_days):
        super().__init__(employee_id, name, basic_salary)
        self.working_days = working_days

    def calculate_salary(self):
        return self.basic_salary * self.working_days


employees = []

while True:
    print("\n===== EMPLOYEE PAYROLL SYSTEM =====")
    print("1. Add Permanent Employee")
    print("2. Add Contract Employee")
    print("3. Display All Employees")
    print("4. Calculate Payroll")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        employee_id = input("Enter employee ID: ")
        name = input("Enter employee name: ")
        basic_salary = float(input("Enter basic salary: "))

        employee = PermanentEmployee(employee_id, name, basic_salary)
        employees.append(employee)
        print("Permanent employee added.")

    elif choice == "2":
        employee_id = input("Enter employee ID: ")
        name = input("Enter employee name: ")
        daily_salary = float(input("Enter salary per day: "))
        working_days = int(input("Enter working days: "))

        employee = ContractEmployee(
            employee_id, name, daily_salary, working_days
        )
        employees.append(employee)
        print("Contract employee added.")

    elif choice == "3":
        if not employees:
            print("No employees available.")
        else:
            for employee in employees:
                employee.display_details()
                print("Calculated Salary:", employee.calculate_salary())

    elif choice == "4":
        total_payroll = 0

        for employee in employees:
            salary = employee.calculate_salary()
            print(employee.name, ":", salary)
            total_payroll += salary

        print("Total Payroll:", total_payroll)

    elif choice == "5":
        print("Exiting payroll system.")
        break

    else:
        print("Invalid choice.")
