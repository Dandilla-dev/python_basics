fruits = ['banana', 'mango', 'apple', 'orange', 'plum', 'pear']
print(fruits)

fruits_tuple = tuple(fruits)
fruits[0] = 'cherry'
print(fruits)
print(fruits_tuple)
# fruits_tupple[0] = 'cherry'
for el in fruits:
    print(el)

print('='*10)

for el in fruits_tuple:
    print(el)

print('='*10)
fruits.append('grape')
print(fruits)
print('='*10)
fruits.insert(3, 'kiwi')
print(fruits)
print('='*10)
fruits.insert(30, 'kiwi')
print(fruits)
print('='*10)
print(fruits[len(fruits)-1])
print(fruits[-1])
print('='*10)
# pop() удаляет и возвращает последний элемент или если передать аргумент, то удалит переданный
print(fruits.pop())
print(fruits)
print('='*10)
print(fruits.pop(3))
print(fruits)
print('='*10)
# .remove() удаляет по значению
fruits.remove('apple')
print(fruits)
print('='*10)
# del удаляет по индексу и не возвращает
del fruits[0]
print(fruits)
print('='*10)
# .index
index = fruits.index('grape')
print(index)
# index = fruits.index('apple')
# if 'apple' in fruits:
#     print(index)
print('=' * 10)
# sorted()
fruits.append('kiwi')
fruits.append('kiwi2')
fruits.append('kiwi1')
fruits.append('kiwi0')
print(fruits)
sorted_fruits = sorted(fruits)
print(sorted_fruits)
print(fruits)
# .sort()
fruits.sort()
print(fruits)
fruits.sort(reverse=True)
print(fruits)

l = sorted(fruits_tuple)
print(l)
# fruits_tuple.sort()

tup1 = [1, 2, 3], [2, 3, 4], [4, 5, 6]


print(type(tup1))
print(tup1)
tup1[0][0] = 100
tup1[0].append(10000)
print(tup1)
list2 = [1, 2, 3, 4]
print(id(list2))
list2.append(1000)
print(id(list2))
list2[0] = 100000
print(id(list2))
# tup1[0] = [4,4,4,4]




fruits.sort(key=len, reverse=True)
print(fruits)




#slice start = 0 stop = len step = 1


fruits_sub = fruits[1:5]
print(fruits_sub)


fruits_sub = fruits[:5]
print(fruits_sub)


fruits_sub = fruits[4:]
print(fruits_sub)


fruits_sub = fruits[::2]
print(fruits_sub)


fruits_sub = fruits[::-1]
print(fruits_sub)




list3 = list(tup1)
print(id(list3))
print(list3)
list4 = list3[:]#list3[0:len(list3):1]
print(id(list4))
print(list4)
list4[0][0]=-500
print(list4)
print(list3)
list5 = list4
print(id(list5))
list4[1]=[-10,-20]
print(list4)
print(list3)
