class Employee:
    language="python"
    salary=532222

    def getInfo(self):
        print(f"The languge is {self.language},The salary is {self.salary}")
    
    def greet(self):
        print("good morning")

harry=Employee()
harry.language="javascript"
harry.getInfo()
harry.greet()