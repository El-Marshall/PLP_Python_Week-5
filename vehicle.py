class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying through the clouds ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing across the ocean 🚤")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling down the street 🚴")

# Polymorphic behavior
vehicles = [Car(), Plane(), Boat(), Bicycle()]
for v in vehicles:
    v.move()