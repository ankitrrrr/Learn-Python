class Employee:
    language="python"
    salary=532222

    def __init__(self,name,salary,language): # dunder method which is automatically called
        self.name=name
        self.slary=salary
        self.language=language
        print("I am creating an objecct")
ankit=Employee("Ankit" ,12000, "javscript")
payal=Employee("Payal",11000,"python")
print(ankit.name , ankit.salary ,ankit.language)
print(payal.name,payal.salary,payal.language)
