print("=============FIRST TASK================")
class ViewCounter:
    def __init__(self, name_page):
        self.name_page = name_page
        self._views = 0

    def __str__(self):
        return f"Page: {self.name_page}, Views: {self._views}"

    @property
    def views(self):
        return self._views

    def add_views(self):
        self._views += 1

c1 = ViewCounter("page1")
c2 = ViewCounter("page2")
c1.add_views()
c1.add_views()
c2.add_views()
print(c1.views)
print(c1)
print(c2)

print("=============SECOND TASK================")
class Cat:
    def speak(self, sound):
       sound("Meow")

class Dog:
    def speak(self, sound):
      sound("Bark")

def voice(animal, sound):
      animal.speak(sound)

voices = []
cat = Cat()
dog = Dog()
voice(cat, print)
voice(dog, voices.append)
print(voices)
voice(dog, print)
voice(cat, voices.append)
print(voices)

print("=============THIRD TASK================")
class Notification:
    def __init__(self, txt):
        self.txt = txt

    def describe(self):
        return f"Notification: {self.txt}"

class EmailNotification(Notification):
    def __init__(self, txt, email):
        super().__init__(txt)
        self.email = email

    def describe(self):
        return f"{super().describe()}, EMAIL: {self.email}"

class SMSNotification(Notification):
    def __init__(self, txt, phone_number):
        super().__init__(txt)
        self.phone_number = phone_number

    def describe(self):
        return f"{super().describe()}, Phone Number: {self.phone_number}"


n1 = Notification("Hello")
n2 = EmailNotification("Hello", "ola@gmail.com")
n3 = SMSNotification("Hello", "12345678")
obj_list = [n1, n2, n3]

for obj in obj_list:
    print(obj.describe())

print("=============FOURTH TASK================")
class BankAccount:
    def __init__(self,owner):
        self.owner = owner
        self._balance = 0
        self._history = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self._balance += amount
        self._history.append(f"Deposit: {amount}")
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        self._history.append(f"Withdraw: {amount}")
        return True

    def get_history(self):
        return self._history[:]

acc1 = BankAccount("Jack")
acc2 = BankAccount("John")
print(acc1.deposit(-59))
print(acc1.deposit(0))
print(acc1.deposit(100))
print(acc1.deposit(50))
print(acc2.deposit(200))
print(acc1.withdraw(30))
print(acc1.withdraw(500))
print(acc1.withdraw(-10))
print(acc2.withdraw(0))
print(acc2.withdraw(70))


print(acc1.balance)
print(acc2.balance)
print(acc1.get_history())
print(acc2.get_history())
