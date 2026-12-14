class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"

    def __repr__(self):
        return f"id {self.id} name: {self.name} salary: {self.salary}"


emp1 = Employee(1000, "Name1", 100_000)
print(emp1.name)
print(emp1)
emp2 = Employee(1001, "Name2", 40_000)
emps = [emp1, emp2]
print(emps)
for e in emps:
    print(e)

person = {"name": "Name", "id":10000, "salary":10000}
person1 = {"fullname":"fullname","id":10001, "salary":10000, "age": 35}
persons = [person1,person]
for p in persons:
    print(p)


# emp3 = Employee(1002, "Name3", 40_000, 34)