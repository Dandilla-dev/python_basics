def print_args(number1, number2):
    print("number1", number1)
    print("number2", number2)

print_args(100,10)

number1 = 10
number2 = 100
print_args(number2, number1)

print_args(number1=number2, number2=number1)
print_args(number2=number2, number1=number1)
print_args(number2, number2=number1)

def make_url(host, port=80, is_https:bool=False):
    schema = "https" if is_https else "http"
    return f"{schema}://{host}:{port}"

print(make_url("group_64.com", 550, True))
print(make_url("group_64.com"))

def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
    """
    class Cat:
    color
    age
    name
    
    cat = (color, age, name)
    
    {name1: cat1, name2: cat2}
    
    """

print(add_tag("python"))
print(add_tag("java"))

def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

print(add_tag("python"))
print(add_tag("java"))