class city:
    def __init__(self,city,rank):
        self.city=city
        self.rank=rank
    def greet(self):
            print("Hello " + self.city)
p1=city("Kathmandu",1)
p1.greet()
      