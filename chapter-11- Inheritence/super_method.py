class Employee:
    def __init__(self):
        print("constructive Employee")
    a = 3

class coder(Employee):
    def __init__(self):
        print("constructive coder")
    b = 4

class mango(coder):
    def __init__(self):
        super().__init__()
        print("constructive mango")
    c = 9

# o = Employee()
# print(o.a)

# f = coder()
# print(f.a, f.b)

j = mango()
print(j.a, j.b, j.c)