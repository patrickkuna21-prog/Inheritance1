class Vehicule:
    def __init__(self,max_speed, mileage, name):
        self.max_speed = max_speed
        self.mileage = mileage
        self.name = name
class Bus(Vehicule):
    pass
School_bus = Bus(180,12,"School Volvo")
print("Vehicule Name:",School_bus.name,"Maximum Speed:",School_bus.max_speed,"Mileage:",School_bus.mileage)