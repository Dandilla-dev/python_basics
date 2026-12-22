from array import array
value = [10, 20, 30, 40, 10, 10]
#array
numbers = array('i', [33000, 20, 30, 40, 10, 10])
print(numbers)
print(numbers.typecode)
print(numbers.itemsize)
numbers.append(50)
print(numbers)
"""
b / B байт 1 - маленькое знаковое / большое беззнаковое число типа char
h / H байт 2 - маленькое число / большое число типа short
i / I байт 4 - целое маленькое число/ целое большое число типа integer иногда 2 байта
l / L байт 4/8 - целое малеьнокое число/большое целове число типа long
q / Q байт 8 long/long
f 4 байта число с плавающей точкой float
d 8 байт число  long long

"""