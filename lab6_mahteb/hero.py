import random
from ability import ability
from armor import armor

class Hero:
    def __init__(self, name, starting_health=100):
        self.name = name
        self.starting_health = starting_health
        self.current_health = starting_health
        self.abilities = []
        self.armors = []

def battle(self, opponent): # chooses a random winner between 2 heroes
    my_list = [self.name, opponent.name]
print(random.choice(my_list))

def add_ability(self, ability): # adds an ability to hero's ability
    self.abilities.append(ability)

def attack(self):
    total_damage = 0
    for ability in self.abilities:
        total_damage += ability.attack() # total_damage + ability.attack() = total_damage
    return total_damage

def add_armor(self,armor):
    self.armors.append(armor)