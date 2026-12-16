password = input('Password: ')
common_password = {'abc123456', '12345678', 'ABC123456'}
def check_password( password):
    has_letter = any(char.isalpha() for char in password)
    has_numbers = any(char.isdigit() for char in password)
    has_special_characters = any(not char.isalnum() for char in password)
    if password in common_password:
        return 'Common password'
    elif has_letter and has_numbers and has_special_characters and len(password) > 8:
        return 'Very Strong password'
    elif has_letter and has_numbers and len(password) >= 8:
        return 'Strong password'
    elif len(password) >= 8:
        return 'Medium password'
    else:
        return 'Weak password'
print(check_password(password))