class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying through the sky ✈️")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling along the path 🚲")

class Boat(Vehicle):
    def move(self):
        print("Sailing across the water 🚤")

vehicles = [Car(), Plane(), Bicycle(), Boat()]

for v in vehicles:
    v.move()