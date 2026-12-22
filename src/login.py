def login(username, password):
    if username == "admin" and password == "admin123":
        return "Login Successful"
    return "Invalid Credentials"


if __name__ == "__main__":
    print(login("admin", "admin123"))