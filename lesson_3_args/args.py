def add_two(a,b):
    return a+b

print(add_two(6,9))

def sum_all(*args):
    res = 0
    for arg in args:
        res += arg
    return res

print(sum_all(1))
print(sum_all(1,2,3))
print(sum_all(1,2,3,4,5,6))

def sum_all(*cherti):
    res = 0
    for chert in cherti:
        res += chert
    return res

print(sum_all())

data = [1,2,3,4]
print(sum_all())
print(sum_all(*data))

"""
если звездочка в определении функции, то собирает переданные позиционные аргументы в кортеж
если звездочка при вызове функции, то распаковывает элементы коллекции (спред) и передает их по отдельности
"""