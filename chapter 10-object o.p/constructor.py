class Employee:
    language = "python"
    salary = 120000


    def __init__(self, name, salary, language):  #dunder method
        self.name = name
        self.salary = salary
        self.language = language
        print("I'm creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")


    @staticmethod
    def greet():
        print("Good Morning")


bhakta = Employee("bhakta", 230000, "java")
bhakta.name = "bhakta"
print(bhakta.name, bhakta.salary, bhakta.language)

# rohan = Employee()