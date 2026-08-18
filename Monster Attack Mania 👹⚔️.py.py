import random

print("Welcome to Monster Attack Mania!")

class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        damage = random.randint(10, 30)
        print(self.name, "attacks for", damage, "damage!")
        return damage


dragon = input("Please choose a name for your dragon: ")
dragon_health = random.randint(80, 200)

print("The health your dragon", dragon, "has is", dragon_health)

my_dragon = Character(dragon, dragon_health)

Goblin_health = random.randint(80, 200)

print("the Goblin is your enemy, his health is", Goblin_health)
my_goblin = Character("Goblin", Goblin_health)

dragon_damage = my_dragon.attack()
print("Your Dragon", dragon, "is attacking the Goblin!")

Goblin_health = Goblin_health - dragon_damage
print("The Goblin has", Goblin_health, "health left")

print("The Goblin is attacking your dragon", dragon)
Goblin_damage = my_goblin.attack()

dragon_health = dragon_health - Goblin_damage
print("Your dragon", dragon, "Has", dragon_health, "health left")

while dragon_health > 0 and Goblin_health > 0:
    ready = input("Are you going to attack the goblin again? (yes/no): ")

    if ready == "yes":
        print("You have chosen to attack the goblin again")
        print("get ready!")

        dragon_damage = my_dragon.attack()
        print("Your dragon", dragon, "Is attacking the Goblin once again keep an eye on the text")

        Goblin_health = Goblin_health - dragon_damage
        print("The Goblin has", Goblin_health, "health left")

        if Goblin_health <= 0:
            print("The goblin has been defeated, You WIN!")
            break

        else:
            print("The Goblin is still standing strong")

        Goblin_damage = my_goblin.attack()
        print("The Goblin is Mad now!, He is attacking again")

        dragon_health = dragon_health - Goblin_damage
        print("Your dragon", dragon, dragon_health, "health left, the battle is almost finished stay strong")
        if dragon_health <=0:
                print("The Goblin Has defeated you, you lose!")
                break
    if ready == "no":
      print("You have chosen No, Which means that giveup, therefor the Goblin Has Won")
      break