from PR_06 import employee_details

def test_employee_details():
    result = employee_details("RJ", "00000", "Engineering", "75000")

    expected = "Employee Name: RJ\nEmployee ID: 00000\nDepartment: Engineering\nSalary: $75000"

    assert result == expected