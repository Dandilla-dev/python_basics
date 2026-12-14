set1 = {6, 7, 14}
print(type(set1))
print(set1)
# print(set1[1])
# количество строк стр в таблице и количество элементов кол
# лоад фактор = кол/стр 0.75
print(len(set1))
set2 = set([10, 17, 17])
print(set2)
tuple1 = ()
list1 = []
set3 = {}
print(type(set3))
set4 = set()
print(type(set4))
# пересечение - элементы которые есть и там и там
print(set1 & set2)
# объединение двух групп
print(set1 | set2)
# симметрическая разность
print(set1 ^ set2)
# элементы которых нет или там или там
print(set1 - set2)
print(set2 - set1)
# complicated O(1) => list O(n)
print(17 in set1)
print(17 in set2)
# add
set1.add(68)
print(set1)
set1.add(3)
print(set1)
set1.add(31)
print(set1)
set1.add(32)
print(set1)
set1.add(19)
print(set1)
set1.add(66)
print(set1)
# remove
set1.remove(3)
print(set1)
# set1.remove(3)
list2 = [6, 7, 14, 68,32, 66, 3]
print(set(list2))
