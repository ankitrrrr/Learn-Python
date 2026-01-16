class Employee:
    company="ITC"
    def show(self):
        print(f"The name of the empoyee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company="ITC Infotech"                        
#     def show(self):                                                       
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.langauge} language")


class Programmer(Employee):
    company="ITC Infotech"
    def showLangauge(self):
        print(f"The name is {self.name} and he is good with{self.langauge} lanaguge")


a=Employee()
b=Programmer()

print(a.company , b.company)