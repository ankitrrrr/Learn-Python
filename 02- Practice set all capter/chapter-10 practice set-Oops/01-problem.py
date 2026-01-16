# Create a class “Programmer” for storing information of few programmers working at Microsoft.

class programmer:
    company="Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary=salary
        self.pin=pin

p=programmer("Ankit" , 1200000, 25032)
print(p.name , p.salary , p.pin)
r=programmer("harry" , 1300000, 25033)
print(r.name , r.salary , r.pin)
