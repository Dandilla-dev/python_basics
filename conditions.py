def barman(age):
    vol = 42 if age > 18 else 1.5
    print(f'Max vol for age {age} is {vol}')

age = 25
barman(age)
age = 17
barman(age)

def check_role_admin(role):
    message = 'Allowed' if role == 'Administrator' else 'Forbidden (403)'
    return message

print(check_role_admin('Administrator'))
print(check_role_admin('User'))