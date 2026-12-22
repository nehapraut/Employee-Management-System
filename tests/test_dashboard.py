from src.dashboard import employees, search_employee, add_employee


def test_search_employee():
    assert search_employee("Rahul")["name"] == "Rahul"


def test_add_employee():
    result = add_employee(4, "Neha", "HR")
    assert result == "Employee Added Successfully"