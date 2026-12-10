# squares = []
# for number in range(10):
#     squares.append(number*number)
#
# print(squares)
import random

# squares = [number * number for number in range(10)]
# print(squares)

# выражение - что хочу сделать
# фор затем имя элемента и итерируемый объект

squares = [number * number for number in range(10) if number % 2 == 0]
print(squares)


print("good" if 10>50 else "bad")


start  = 10
end = 100
quantity = 10
random_list = [random.randint(start,end) for _ in range(quantity)]
print(random_list)

unique_numbers = random.sample(range(start, end+1), quantity)
print(unique_numbers)

