#logical operators "and", "or", "not"

def check_army(age):
    #return age >= 18 and age < 45
    return 18 <= age < 45

check = check_army(20)
print(f'Is the person aligible for the army? {check}')
check = check_army(17)
print(f'Is the person aligible for the army? {check}')
check = check_army(50)
print(f'Is the person aligible for the army? {check}')