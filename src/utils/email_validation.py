import re 
def user_email_validation(email):
    pattern = r".+@.+\..+"
    flag = re.match(pattern, email)

    return flag is not None