from functools import wraps


def my_logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling function {func.__name__}")
        res = func(*args, **kwargs)
        print(res)
        print("finished")
        return res
    return wrapper


@my_logger
def hello(name="Group 64"):
    return f"Hello {name}"

print(hello("Name1"))
print(hello())

@my_logger
def sum(a, b):
    return a + b


sum(10, 20)