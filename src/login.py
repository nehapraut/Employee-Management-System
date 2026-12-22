def login(username, password):
    if not username or not password:
        return "Username and password are required"

    if username == "admin" and password == "admin123":
        return "Login Successful"

    return "Invalid Credentials"


def logout():
    return "User Logged Out"

def reset_password():
    return "Password reset request submitted"