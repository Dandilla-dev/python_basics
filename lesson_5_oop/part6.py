class Computer:
    def __init__(self, cpu, ram, ssd, brand):
        self.cpu = cpu
        self.ram = ram
        self.ssd = ssd
        self.brand = brand

    def __str__(self):
        return f"Brand: {self.brand}, CPU: {self.cpu}, RAM: {self.ram}, SSD: {self.ssd}"

    def is_windows11_compatible(self):
        return self.ssd >= 64 and self.ram >= 4


class Laptop(Computer):
    def __init__(self, cpu, ram, ssd, brand, hours, weight):
        super().__init__(cpu, ram, ssd, brand)
        self.hours = hours
        self.weight = weight

    def __str__(self):
        return (f"{super().__str__()}, hours: {self.hours}, "
                f"weight: {self.weight}")


class Smartphone(Laptop):
    def __init__(self, cpu, ram, ssd, brand, hours, weight, imei):
        super().__init__(cpu, ram, ssd, brand, hours, weight)
        self.imei = imei

    def __str__(self):
        return f"{super().__str__()}, IMEI: {self.imei}"

    def is_windows11_compatible(self):
        return super().is_windows11_compatible() and "Intel" in self.cpu


class Smartphone_1():
    def __init__(self, laptop: Laptop, imei):
        self.laptop = laptop
        self.imei = imei


l1 = Laptop("Intel i9", 64, 512, "Acer", 3.5, 2.1)
print(l1)
print(l1.is_windows11_compatible())
"""
class Person:
 def __init__(self, id: str, name: str, address: Address):
        self.id = id
        self.name = name
        self.address = address


class Address:
def __init__(self, country: str, city: str, street: str, bld: int):

"""
