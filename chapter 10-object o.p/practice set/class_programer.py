class programer:
    company = "microsoft"
    
    def __init__(self, name, salary, pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode
        

b = programer("bhakta", 23000, 45673)
print(b.name, b.salary, b.pincode, b.company)

r = programer("rohan", 3400000, 52453)
print(r.name, r.salary, r.pincode, r.company)