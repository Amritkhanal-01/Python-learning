class smartdevice:
    def __init__(self,name,brand):
        self.name=name
        self.brand=brand
        self._status="off"
    def toggle_power(self):
        self._status="on" if self._status=="off" else "off"
        return f"{self.name} is {self._status}"
class smartlight(smartdevice):
    def __init__(self, name, brand,brightness=100):
        super().__init__(name, brand)
        self.brightness=brightness
    def set_brightness(self,level):
        self.brightness=level
        return f"brightness set to {self.brightness}"
my_bulb = smartlight("Bedroom Light", "Philips")
print(my_bulb.toggle_power())    