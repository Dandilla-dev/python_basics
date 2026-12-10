import random, time
from time import perf_counter

def fill_random_integer(length:int, start:int, stop:int) -> list[int]:
    res = []
    for _ in range(length):
        res.append(random.randint(start, stop))
    return res

def binary_search(lst, item):
    left = 0
    right = len(lst) - 1
    while left <= right:
        mid = (left + right) // 2
        if lst[mid] == item:
            return mid
        elif lst[mid] < item:
            left = mid + 1
        elif lst[mid] > item:
            right = mid - 1
    return -left-1

lst = fill_random_integer(10, 1, 20)
print(f'Origin list = {lst}')
lst_sorted = sorted(lst)
print(f'Sorted list = {lst_sorted}')
index = binary_search(lst_sorted, 10)
print(f'Index = {index}')

# arr = [5,2,8,1]
# for j in range(len(arr)-1):
#     for i in range (len(arr)-1-j):
#         if arr[i] > arr[i+1]:
#             tmp = arr[i]
#             arr[i] = arr[i+1]
#             arr[i+1] = tmp
#
# print(arr)



