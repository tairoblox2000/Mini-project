import secrets
import string

pass_length = int(input('Enter your password length: '))
password = ''
def generate_password(pass_length):
    if pass_length > 9999:
        return ('Password too long!')
    elif pass_length < 8:
        return ('Password too short!')
    every_char = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(every_char) for i in range(pass_length))
    return password
print(generate_password(pass_length))