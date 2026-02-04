class info:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def get_info(self):
        return f"{self.name} is {self.age}"
p1=info("Amrit",19)
print(p1.get_info())    
