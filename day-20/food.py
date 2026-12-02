from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("red")
        self.shapesize(stretch_len=0.5,stretch_wid=0.5,outline=1)
        self.penup()
        
    def location_randomizer(self):
        random_x = random.randint(a=-280, b=280)
        random_y = random.randint(a=-280, b=280)
        random_location = (random_x, random_y)
        self.setposition(random_location)
        return self
    
    def collision_verifier(self, t1, t2, distance=21):
        if t1.distance(t2) < distance:
            return True
        return False