class birth:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def birthday(self):
        self.age += 1
        print(f"congo you are now {self.age},{self.name}")
p1=birth("Amrit",19)
p1.birthday()
p1.birthday()  
p1.birthday()   