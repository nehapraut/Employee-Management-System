employees = [
    {"id": 1, "name": "Rahul", "department": "IT"},
    {"id": 2, "name": "Priya", "department": "HR"},
    {"id": 3, "name": "Amit", "department": "Finance"}
]


def dashboard():
    print("Employee Management Dashboard")
    print("Total Employees:", len(employees))


def view_employees():
    for employee in employees:
        print(employee)


def add_employee(emp_id, name, department):
    employees.append({
        "id": emp_id,
        "name": name,
        "department": department
    })
    return "Employee Added Successfully"

def search_employee(name):
    for employee in employees:
        if employee["name"].lower() == name.lower():
            return employee
    return "Employee Not Found"