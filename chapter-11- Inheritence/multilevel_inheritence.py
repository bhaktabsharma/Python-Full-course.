class Employee:
    a = 3

class coder(Employee):
    b = 4

class mango(coder):
    c = 9

o = Employee()
print(o.a)

f = coder()
print(f.a, f.b)

j = mango()
print(j.a, j.b, j.c)