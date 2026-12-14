def get_am_pm(hour):
    if 0 <= hour < 12:
        return 'AM'
    elif 12 <= hour < 24:
        return 'PM'
    else:
        return 'Invalid Hours'


am_pm = get_am_pm(10)
print(am_pm)
am_pm = get_am_pm(20)
print(am_pm)
am_pm = get_am_pm(30)
print(am_pm)