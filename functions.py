def hello():
    print('Hello World')
hello()

def pi():
    return 3.1415926


print(f'pi = {pi()}')

def greet(name):
    print(f'Hello {name}')

greet('James')

def get_circunference(radius):
    return 2 * pi() * radius

res = get_circunference(5)
print(f'Circunference = {res}')