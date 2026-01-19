class Employee:
    a = 3

    @classmethod
    def show(cls):
        print(f"the class attribute is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]


        
b = Employee()
b.a = 23


b.name = "Bhakta Sharma"
print(b.fname, b.lname)


b.show()