# Digital Citizenship Helper App

def greet():
    print("Welcome to Digital Citizenship Helper!")

def check_password_strength(password):
    if len(password) < 6:
        return "Weak password"
    elif len(password) < 10:
        return "Medium password"
    else:
        return "Strong password"

def is_safe_url(url):
    return url.startswith("https://")

greet()
print(check_password_strength("mypassword123"))
print(is_safe_url("https://google.com"))