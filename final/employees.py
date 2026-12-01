import random


EMPLOYEE_FILE = "final\\employees.txt"
EMPLOYEE_ORDERS_FILE = "final\\employee_orders.txt"


def get_employee_numbers():
    employee_numbers = []
    with open(EMPLOYEE_FILE, "r") as file:
        for line in file:
            employee_number = line.strip()
            if employee_number != "":
                employee_numbers.append(employee_number)
    return employee_numbers


def generate_employee_number():
    employee_numbers = get_employee_numbers()
    while True:
        employee_number = "190" + str(random.randint(1000, 9999))
        if employee_number not in employee_numbers:
            with open(EMPLOYEE_FILE, "a") as file:
                file.write(f"{employee_number}\n")
            return employee_number


def register_employee():
    while True:
        name = input("Enter the employee's name: ").strip()
        if name != "":
            break
        print("Please enter a name.")

    employee_number = generate_employee_number()
    print(f"{name}'s employee number is {employee_number}.")


def get_employee_discount():
    employee_numbers = get_employee_numbers()
    if len(employee_numbers) == 0:
        print("No employee numbers are registered. Register an employee first.")
        return 0.0, ""

    while True:
        employee_number = input(
            "Enter employee number (press Enter if not an employee): "
        ).strip()
        if employee_number == "":
            return 0.0, ""
        if employee_number in employee_numbers:
            return 0.50, employee_number
        print("Employee number not found. Please try again.")


if __name__ == "__main__":
    register_employee()
