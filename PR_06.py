
import sys

# Function to display employee details
def employee_details(name, employee_id, department, salary):
    return (f"Employee Name: {name}\n"
            f"Employee ID: {employee_id}\n"
            f"Department: {department}\n"
            f"Salary: ${salary}")

# Main program
if __name__ == "__main__":

    # Get details from command-line arguments
    name = sys.argv[1]
    employee_id = sys.argv[2]
    department = sys.argv[3]
    salary = sys.argv[4]

    # Display employee details
    print("\nEmployee Details:\n")
    print("-----------------------------")
    print(employee_details(name, employee_id, department, salary))
