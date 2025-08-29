class vehicle:
    def __init__(self,name,max_speed,fare):
        self.name=name
        self.max_speed=max_speed
        self.fare=fare

class bus(vehicle):
    pass
school_bus=bus("volto",200,5000)
print("vehicle name:",school_bus.name,"speed:",school_bus.max_speed,"fare:",school_bus.fare)
