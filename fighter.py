import random
import os


class Aim():
    def __init__(self):
        self.health = random.randint(5,10)
        self.power = random.randint(3,8)
        self.turbot = random.randint(5,10)
        self.it_alive = True
        
    def hit(self,gamer):
        attack = self.power - gamer.turbot
        gamer.health -= attack
        if gamer.health <= 0:
            gamer.it_alive = False
            
class Gamer():
    def __init__(self):
        self.health = 40
        self.power = 7
        self.turbot = 2
        self.it_alive = True
        
    def hit(self,aimm):
        attack = self.power - aimm.turbot
        aimm.health -= attack
        if aimm.health <= 0:
            aimm.it_alive = False           

     
   