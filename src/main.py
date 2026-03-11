# Digital Citizenship Helper App

def greet():
    print("Welcome to Digital Citizenship Helper!")

def check_password_strength(password):
    if not password:
        return "Error: password is empty"
    if len(password) < 6:
        return "Weak password"
    elif len(password) < 10:
        return "Medium password"
    else:
        return "Strong password"

def is_safe_url(url):
    if not url:
        return "Error: URL is empty"
    return "Safe ✅" if url.startswith("https://") else "Not safe ❌"

def mask_email(email):
    parts = email.split("@")
    return parts[0][0] + "***@" + parts[1]

greet()
print(check_password_strength("mypassword123"))
print(is_safe_url("https://google.com"))
print(mask_email("student@gmail.com"))