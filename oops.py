# class syntax

class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("Hi",self.name)
s1=student("Tanisha")
s1.show()

class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def describe(self):
        print(self.color,self.brand)

car1 = car("Toyota","red")
car2 = car("Honda","blue")
car1.describe()
car2.describe()

print(car1.brand)


class human:
    def __init__(self,name,job,address):
        self.name=name
        self.job=job
        self.address=address

    def display_info(self):
        print(self.name,self.job,self.address)

tarzan = human("Tarzen","JOB","Jaipur")
tarzan.display_info()
        