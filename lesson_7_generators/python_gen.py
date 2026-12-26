numbers = [number for number in range(1, 6)]
print(numbers)


numbers_generator = (number for number in range(1, 6))
print(numbers_generator)
for number in numbers_generator:
    print(number)


for letter in "cat":
    print(letter)


numbers_generator_sq = (number * number for number in range(1, 6) if number % 2)
print(numbers_generator_sq)
for number in numbers_generator_sq:
    print(number)


numbers_sq = [number * number for number in range(1, 6) if number % 2]
print(numbers_sq)








values = (number for number in range(1, 3))
print(next(values))
print(bool(0))
print(bool(-10000000))
print(next(values, "no more value"))
print(next(values, "no more value"))
print(next(values, "no more value"))


def make_numbers():
    return [1,2,3]


print(make_numbers())


def count_(start):
    while start>0:
        yield start
        start-=1




print(count_(4))
for number in count_(4):
    print(number)




def make_messages(names):
    for name in names:
        yield f"hello, {name}"




ns = ["name1","name2","name3"]


print(make_messages(ns))
for n in make_messages(ns):
    print(n)


values = (number for number in range(1, 3))
for n in values:
    print(n)


print("================")
for n in values:
    print(n)




"""
когда последовательность большая и не нужно хранить ее целиком
когда значения можно вычислять по одному
когда обработка должна начинаться до подготовки всех результатов
когда данные можно последовательно передавать от одного шага к следующему
"""
