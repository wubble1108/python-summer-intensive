class player:

    def __init__(self,n,h,a):
        self.name = n
        self.health = h
        self.attack_power = a
    def introduce(self):
        print("Name:", self.name)
        print("Health:", self.health)
        print("Attack:", self.attack_power)

    def is_alive(self):
        if self.health > 0:
            return True    
        return False

    def attack(self,enemy):
        guns = [Ghost,vandal,Operator]
        gun = random.choices(guns,weights = [50,30,20],k = 1)[0]
        self.attack_power = gun.damage()
        enemy.health -= self.attack_power
        print(f"{self.name} attacks {enemy.name} with a {gun.name} for {self.attack_power} damage")
        if enemy.is_alive() == False:
            print(f"{enemy.name} has died") 
        elif enemy.is_alive() == True:
            print(f"{enemy.name} has {enemy.health} hp remaining")    
    def start(self,enemy):
        choices = ["attack","heal"]
        round = 1
        while self.is_alive() and enemy.is_alive():
            print(f"\n _______ROUND{round}_______")
            round += 1
            chosen = random.choices(choices,weights = [80,20])[0]
            if chosen == "attack":
                self.attack(enemy)
            if chosen == "heal":
                self.heal()
            if enemy.is_alive():
                chosen = random.choices(choices,weights = [80,20])[0]
                if chosen == "attack":
                    enemy.attack(self)
                if chosen == "heal":
                    enemy.heal()
    def heal(self):
        health_add = random.randint(1,10)
        self.health += health_add
        print(f"{self.name} healed them for {health_add} hp")
        print(f"{self.name} has {self.health} hp remaining")
class Gun:
    def __init__(self,name,min,max):
        self.name = name
        self.min_damage = min
        self.max_damage = max
    def damage(self):
        damage = random.randint(self.min_damage,self.max_damage)
        return damage
import random
vandal = Gun("Vandal",10,30)
Ghost = Gun("Ghost",2,10)
Operator = Gun("Operator",20,50)

p1 = player("Jett",100,1)       
p2 = player("Raze",100,1)
p1.start(p2)



