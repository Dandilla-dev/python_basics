#1,1,4,7,20,20,20,30,100
from bisect import insort, bisect_left, bisect_right

numbers = []
insort(numbers, 20)
insort(numbers, 1)
insort(numbers, 4)
insort(numbers, 100)
insort(numbers, 1)
insort(numbers, 7)
insort(numbers, 30)
insort(numbers, 20)
insort(numbers, 20)
insort(numbers, 20)
print(numbers)

# def get_numbers_range(list, min_, max_):
#     res = []
#     for num in list:
#         if min_ <= num <= max_:
#             res.append(num)
#     return res
#
# print(get_numbers_range(numbers, 4, 20))

def get_numbers_range(list_, min_, max_):
    left = bisect_left(list_, min_)
    right = bisect_right(list_, max_)
    return list_[left:right]

print(get_numbers_range(numbers, 4, 20))

print(bisect_left(numbers, 20))
print(bisect_right(numbers, 20))
print(len(numbers[bisect_left(numbers, 20):bisect_right(numbers, 20)]))