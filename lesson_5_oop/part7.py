#duck typing

class Console:
    def write(self, msg):
        print(msg)


class Buffer:
    def __init__(self):
        self.data = []

    def write(self, msg):
        self.data.append(msg)



def send(obj, msg):
    obj.write(msg)

c1 = Console()
print(type(c1))
b1 = Buffer()
print(type(b1))

message = "hello"
send(c1, message)
print(b1.data)
send(b1, message)
# print(b1.data)
send(b1, message)
send(b1, message)
send(b1, message)
print(b1.data)