class Employee:
    a = 3

    @classmethod
    def show(cls):
        print(f"the class attribute is {cls.a}")

b = Employee()
b.a = 23
b.show()