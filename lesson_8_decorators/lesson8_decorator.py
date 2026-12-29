def get_message():
    return "Ready"


message_function = get_message
print(message_function())

def my_logger(func):
    def wrapper():
        print("calling")
        res = func()
        print(res)
        print("finished")
        return res
    return wrapper


get_message = my_logger(get_message)
print(get_message())
get_message()