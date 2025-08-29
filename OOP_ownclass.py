class Superhero:
    def __init__(self, name, power, origin):
        self._name = name
        self._power = power
        self._origin = origin

    def introduction(self):
        print(f"I am {self._name} from {self._origin} and I use {self._power} to save the world against the forces of evil!")

class TheFlash(Superhero):
    def __init__(self, real_name, power, origin):
        super().__init__("The Flash", power, origin)
        self._real_name = real_name

class Superman(Superhero):
    def __init__(self, real_name, power, origin):
        super().__init__("Superman", power, origin)
        self._real_name = real_name

# Create instances
hero_one = TheFlash("Barry Allen", "super speed", "Central City")
hero_two = Superman("Clark Kent", "super strength", "Krypton")

# Call methods
hero_one.introduction()
hero_two.introduction()