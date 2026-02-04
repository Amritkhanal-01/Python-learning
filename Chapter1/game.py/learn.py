class car():
    def __init__(self,brand,year,cc):
        self.brand=brand
        self.year=year
        self.cc=cc
    def greet(self):
        print(f"{self.brand},{self.year},{self.cc}")  

p1=car("toyota",2008,2000)
p2=car("Audi",2012,1100)

p1.greet()
p2.greet()