class Employee:
    language="python"
    salary=532222

    def getInfo(self):
        print(f"The languge is {self.language},The salary is {self.salary}")
    
    @staticmethod
    def greet(self):
        print("good morning")

ankit=Employee()
ankit.language="javascript"
ankit.getInfo()
