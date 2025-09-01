class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin
        self._energy = 100  # Encapsulation: private attribute

    def use_power(self):
        if self._energy >= 10:
            print(f"{self.name} uses {self.power} 💥!")
            self._energy -= 10
        else:
            print(f"{self.name} is too tired to use {self.power}... 😴")

    def recharge(self):
        self._energy = 100
        print(f"{self.name} is fully recharged ⚡")

    def get_status(self):
        return f"{self.name} from {self.origin} has {self._energy}% energy left."

# Inheritance layer
class FlyingHero(Superhero):
    def use_power(self):
        if self._energy >= 20:
            print(f"{self.name} takes off and flies through the sky! 🦸‍♂️✈️")
            self._energy -= 20
        else:
            print(f"{self.name} can't fly right now... low energy.")

# Example usage
hero1 = Superhero("Voltman", "Electric Blast", "Togo")
hero2 = FlyingHero("SkyQueen", "Wind Surge", "Cloud City")

hero1.use_power()
hero2.use_power()
print(hero1.get_status())
print(hero2.get_status())