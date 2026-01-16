class Employee:
    a=1

class Programmer(Employee):  # Programmer comes Employee class
    b=2

class Manager(Programmer):    # Manager comes programmer class
    c=3

o = Employee()
print(o.a) # isme a print hoga b or c nhi hoga

o=Programmer()
print(o.a , o.b )   # isme a print hoga b hoga but c nhi hoga 

o=Manager()
print(o.b , o.c)  # isme b print hoga c hoga but a nhi hoga 