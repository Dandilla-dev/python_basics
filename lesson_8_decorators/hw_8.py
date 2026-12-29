from functools import wraps

print("========================First===============")

def apply_to_all(values, operation):
    new_values = []
    for e in values:
        res = operation(e)
        new_values.append(res)
    return new_values

def to_upper(text):
    return text.upper()

def add_one(number):
    return number + 1

words = ["hello", "world"]
print(apply_to_all(words, to_upper))
print(apply_to_all([1, 2, 3], add_one))
print(words)

print("========================Second===============")

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet

hello = make_greeter("Hello")
aloha = make_greeter("Aloha")
print(hello("Danila"))
print(aloha("Danila"))
print(hello("Anna"))
print(aloha("Anna"))

print("========================Third===============")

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

a = MySet()
a.add(1)
a.add(5)
print(a.add(5))
b = MySet()
b.add(5)
b.add(21)
empty = MySet()
c = MySet()
c.add(100)
same = MySet()
same.add(5)
same.add(1)
print(list(a.union(b)))
print(list(a.intersection(b)))
print(list(a.difference(b)))
print(a.is_subset(b))
print(a.is_subset(a.union(b)))
print(a.is_subset(same))
print(list(a.difference(same)))
print(list(a.intersection(c)))
print(list(a.union(empty)))
print(empty.is_subset(a))
print(21 in b)
print(37 in b)
print(b.remove(21))
print(b.remove(21))
print(list(b))
print(list(a))

print("========================Fourth===============")
def run_once(func):
    seen = MySet()
    @wraps(func)
    def wrapper(*args):
        if args in seen:
            return False
        func(*args)
        seen.add(args)
        return True
    return wrapper

message = []
@run_once
def save(text):
    message.append(text)

print(save("привет"))
print(save("привет"))
print(save("пока"))
print(message)
print(save.__name__)

log_messages = []

@run_once
def log(text):
    log_messages.append(text)

print(log("привет"))
print(log_messages)