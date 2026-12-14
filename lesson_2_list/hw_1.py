
from time import perf_counter

def linear_search(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return -1

def binary_search(items, target):
    left = 0
    right = len(items)
    while left < right:
        mid = (left + right) // 2
        if items[mid] < target:
            left = mid + 1
        else:
            right = mid
    if left < len(items) and items[left] == target:
        return left
    return -left-1


for size in [1_000, 10_000, 100_000, 1_000_000]:
    list1 = list(range(size))
    target = size-1

    start = perf_counter()
    linear_search(list1, target)
    linear_time = perf_counter() - start
    start = perf_counter()
    binary_search(list1, target)
    binary_time = perf_counter() - start
    print(f'List size = {size}')
    print(f'Linear search {linear_time*1000} ms')
    print(f'Binary search {binary_time * 1000} ms')
