def greet(name):
    return f'Hello, {name}!'

another_greet = greet
print(another_greet)
print(another_greet("Name"))
print(another_greet is greet)

def apply_callback(callback, name):
    return callback(name)

res = apply_callback(greet, "Name 1")
print(res)

