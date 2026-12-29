# numbers = [10, 20, 30, 40]
#
#
# def add_number(numbers, number):
#     if number not in numbers:
#         numbers.append(number)
#
#
# add_number(numbers, 50)
# print(numbers)
# add_number(numbers, 20)
# print(numbers)
#
# buckets = [[], [], [], []]
# print(10 % 4)  # 2
# print(4 % 4)  # 0
# print(8 % 4)  # 0
# print(15 % 4)  # 3
# numbers = [10, 4, 8, 15]
# # buckets = [[4,8],[],[10],[15]]
# for n in numbers:
#     index = n % 4
#     buckets[index].append(n)
#
# print(buckets)
# n = 10
# index = n % 4
# print(n in buckets[index])
# n = 14
# index = n % 4
# print(n in buckets[index])
# # apple
# print(hash("apple"))  # 31 + a(ASKII)97*11+p(ASKII)*11=
# print(hash(10))


"""
lf = 0.75
capacity = 4
size = 2
2/4=0.5<.75
3/4=0.75 <.75 False=>
"""


class MySet:
    def __init__(self, capacity=16, load_factor=0.75):
        self._capacity = capacity
        self._load_factor = load_factor
        self._size = 0
        self._buckets = [[] for _ in range(capacity)]
        # [number for number in ra

    def _get_bucket_index(self, element):
        return hash(element) % self._capacity

    def add(self, element):
        index = self._get_bucket_index(element)
        bucket = self._buckets[index]
        if element in bucket:
            return False
        if self._size + 1 > self._load_factor * self._capacity:
            self._resize()
            index = self._get_bucket_index(element)
            bucket = self._buckets[index]

        bucket.append(element)
        self._size += 1
        return True

    def _resize(self):
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0

        for bucket in old_buckets:
            for e in bucket:
                index = self._get_bucket_index(e)
                self._buckets[index].append(e)
                self._size += 1


    def __len__(self):
        return self._size

    def remove(self,element):
        index = self._get_bucket_index(element)
        bucket = self._buckets[index]
        if element in bucket:
            bucket.remove(element)
            self._size -= 1
            return True
        return False


    def __contains__(self, element):
        index = self._get_bucket_index(element)
        bucket = self._buckets[index]
        if element in bucket:
            return True
        return False


    def __iter__(self):
        for bucket in self._buckets:
            for e in bucket:
                yield e

    def union(self, other):
        new_set = MySet()
        for element in self:
            new_set.add(element)
        for element in other:
            new_set.add(element)
        return new_set

    def intersection(self, other):
        new_set = MySet()
        for element in self:
            if element in other:
                new_set.add(element)
        return new_set

    def difference(self, other):
        new_set = MySet()
        for element in self:
            if element not in other:
                new_set.add(element)
        return new_set

    def is_subset(self, other):
        for element in self:
            if element not in other:
                return False
        return True


my_set = MySet()
print(my_set)
my_set.add(10)
my_set.add(11)
my_set.add(1)
my_set.add(12)
print(my_set)


my_set.add(32)
my_set.add(18)

# for i in my_set:
#     print(i)
#
my_set.add(110)
my_set.add(111)
my_set.add(113)
my_set.add(112)
my_set.add(1113)
my_set.add(1112)
my_set.add(213)
my_set.add(212)



for i in my_set:
    print(i)