#:=  name := expression
import random

if (length := len("group 64")) > 5:
    print(length)

length = len("group 64")
if length > 5:
    print(length)

# if (command := input("Enter command>>>")):
#     print("you entered", command)
#
# print(command)

# while (command := input("Enter command>>>")) != "exit":
#     print("you entered", command)
#
# print(command)

odd_numbers = [n for _ in range(10) if (n := random.randint(0, 100)) % 2]
print(odd_numbers)

print(n)
