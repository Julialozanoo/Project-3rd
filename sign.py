from js import document

def verify_account():
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    result = document.getElementById("result")

    if len(username) < 7:
        result.innerHTML = "Username must be at least 7 characters."
        return

    has_letter = any(c.isalpha() for c in password)
    has_number = any(c.isdigit() for c in password)
    long_enough = len(password) >= 10

    if not has_letter:
        result.innerHTML = "Password must have at least 1 letter."
        return

    if not has_number:
        result.innerHTML = "Password must have at least 1 number."
        return

    if not long_enough:
        result.innerHTML = "Password must be at least 10 characters."
        return

    result.innerHTML = "Account created successfully"

    document.getElementById("username").value = ""
    document.getElementById("password").value = ""