class Vehicule:
    def __init__(self,capacity):
        self.capacity = capacity
    def fare(self):
        return self.capacity * 100
class Bus(Vehicule):
    def fare(self):
        base_fare = super().fare()
        total_fare = base_fare + (0.1 * base_fare)
        return total_fare
bus = Bus(50)
print("Total Bus fare is:", bus.fare())