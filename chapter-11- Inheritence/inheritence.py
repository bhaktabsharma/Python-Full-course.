class Employee:
    name = "Default name"
    language = "python"
    company = "ITC"
    def show(self):
        print(f"The name of the Employee is {self.name} , and the company is {self.company}")

class Programar(Employee):
    company = "ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")


a = Employee()
b = Programar()
b.show()
b.showlanguage()    
print(a.company, b.company)
