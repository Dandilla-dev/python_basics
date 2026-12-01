list1 = [20, 20, 15, 10, 20]
print(list1)
print(f'list1[2] = {list1[2]}')
# print(f'list1[2] = {list1[5}')
print(f'list1 length = {len(list1)}')
number = 12345676
print(f'count digits in {number} = {len(str(number))}')

def sum_list1(list0):
    total = 0
    i = 0
    while i < len(list0):
        total += list0[i]
        i += 1
    return total

def sum_list2(list0):
    total = 0
    for i in range (len(list0)):
        total += list0[i]
    return total

def sum_list3(list0):
    total = 0
    for item in list0:
        total += item
    return total

res = sum_list1(list1)
print(f'sum of list1 v1 = {res}')
res = sum_list2(list1)
print(f'sum of list2 v2 = {res}')
res = sum_list3(list1)
print(f'sum of list1 v3 = {res}')

