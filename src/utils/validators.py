def validate_age(age):
    flag = age >= 18
    print(f"Возраст валиден: {flag}")
    return flag

def validate_email(email):
    flag = "@" in email and "." in email 
    print(f"Email валиден: {flag}")
    return flag
