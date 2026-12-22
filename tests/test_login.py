from src.login import login, logout, reset_password


def test_valid_login():
    assert login("admin", "admin123") == "Login Successful"


def test_invalid_login():
    assert login("user", "wrong") == "Invalid Credentials"


def test_logout():
    assert logout() == "User Logged Out"


def test_reset_password():
    assert reset_password() == "Password reset request submitted"