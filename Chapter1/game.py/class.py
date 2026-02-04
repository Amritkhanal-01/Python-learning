class car:
  def __init__(self,car):
     self.car=car
  def greet(self):
   return "hello " + self.car
  def welcome(self):
    message=self.greet()
    print(message +"Welcome Nigga")

p1=car("bmw ")
p1.welcome()

   