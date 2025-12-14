#Step 1 creating employees dictionary
employees = {
     101: {"name": "Satya", "age": 27, "department": "HR", "salary": 50000},
    102: {"name": "Anu", "age": 24, "department": "IT", "salary": 60000},
     103: {"name": "Mahati", "age": 21, "department": "HR", "salary": 50000},
    104: {"name": "Siri", "age": 21, "department": "HR", "salary": 360000},
     105: {"name": "NEHA", "age": 26, "department": "HR Executive", "salary": 150000},
    106: {"name": "Anusha", "age": 25, "department": "IT Executive", "salary": 160000},
     107: {"name": "Maha", "age": 27, "department": "Production", "salary": 50000},
    108: {"name": "Abhi", "age": 24, "department": "Logistics", "salary": 70000},
     109: {"name": "Soni", "age": 23, "department": "admin", "salary": 80000},
    110: {"name": "Anagha", "age": 24, "department": "IT", "salary": 30000},
}
# Step 2 Defining the menu system
def main_menu():
    while True:
        print("\n********* Employee Management System (EMS) **********")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            print("Thank you.EXIT")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")
# Add Employee Funtionality
def add_employee():
    print("\n--- Add Employee ---")

    # Ask for emp_id and validate uniqueness
    while True:
        try:
            emp_id = int(input("Enter Employee ID (number): "))
            if emp_id in employees:
                print("This Employee ID already exists. Please enter a new ID.")
            else:
                break
        except ValueError:
            print("Please enter a valid number for Employee ID.")

    name = input("Enter Employee Name: ").strip()

    while True:
        try:
            age = int(input("Enter Employee Age (number): "))
            break
        except ValueError:
            print("Please enter a valid number for Age.")

    department = input("Enter Employee Department: ").strip()

    while True:
        try:
            salary = float(input("Enter Employee Salary (number): "))
            break
        except ValueError:
            print("Please enter a valid number for Salary.")
# Store in dictionary
    employees[emp_id] = {
        "name": name,
        "age": age,
        "department": department,
        "salary": salary
    }

    print(f"Employee {name} (ID: {emp_id}) added successfully!")


def view_employees():
    print("\n--- View All Employees ---")

    if not employees:
        print("No employees available.")
        return

    # Table header
    print(f"{'ID':<8}{'Name':<15}{'Age':<6}{'Department':<15}{'Salary':<10}")
    print("-" * 54)

    # Table rows
    for emp_id, details in employees.items():
        print(f"{emp_id:<8}{details['name']:<15}{details['age']:<6}{details['department']:<15}{details['salary']:<10}")


def search_employee():
    print("\n--- Search Employee ---")

    try:
        emp_id = int(input("Enter Employee ID to search: "))
    except ValueError:
        print("Please enter a valid number for Employee ID.")
        return

    if emp_id in employees:
        details = employees[emp_id]
        print("\nEmployee Found ✅")
        print(f"Name       : {details['name']}")
        print(f"Age        : {details['age']}")
        print(f"Department : {details['department']}")
        print(f"Salary     : {details['salary']}")
    else:
        print("Employee not found.")


# Run the program
if __name__ == "__main__":
    main_menu()

#************************OUTPUT*********************************














