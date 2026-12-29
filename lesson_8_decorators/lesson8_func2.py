def get_greeter(greeting):
    def greet(name):
        return f"{greeting} {name}"
    return greet

gr1 = get_greeter("Happy Hanuka")
gr2 = get_greeter("Merry Christmas")
gr3 = get_greeter("Happy New Year")
print(gr1("Vladimir"))
print(gr2("Sergey"))
print(gr3("Ilya"))