from turtle import Turtle

class Snake():
    def __init__(self, starting_length=3):
        self.distance = 21
        self.last_direction = ""
        self.new_direction = "right"
        self.turn_coordinates = []
        self.segments = []
        for _ in range(starting_length):
            new_segment = Turtle("square")
            new_segment.penup()
            self.segments.append(new_segment)
        for id, segment in enumerate(self.segments):
            segment.setposition((segment.xcor() - (id * self.distance), 0))
        # screen.update()
        
    def add_snake_segment(self):
        new_segment = Turtle("square")
        new_segment.penup()
        self.segments.append(new_segment)
        
    def collision_verifier(self):
        for i, head in enumerate(self.segments):
            for body in self.segments[i+1:]:
                if head.distance(body) < 20:
                    return True
            return False
        
    def goUp(self):
        if self.last_direction and self.new_direction == "up":
            return
        elif self.new_direction == "down":
            return
        else:
            self.last_direction = self.new_direction
            self.new_direction = "up"
            self.turn_coordinates.append({self.new_direction: self.segments[0].pos()})
    
    def goDown(self):
        if self.last_direction and self.new_direction == "down":
            return
        elif self.new_direction == "up":
            return
        else:
            self.last_direction = self.new_direction
            self.new_direction = "down"
            self.turn_coordinates.append({self.new_direction: self.segments[0].pos()})
        
    def goLeft(self):
        if self.last_direction and self.new_direction == "left":
            return
        elif self.new_direction == "right":
            return
        else:
            self.last_direction = self.new_direction
            self.new_direction = "left"
            self.turn_coordinates.append({self.new_direction: self.segments[0].pos()})
        
    def goRight(self):
        if self.last_direction and self.new_direction == "right":
            return
        elif self.new_direction == "left":
            return
        else:
            self.last_direction = self.new_direction
            self.new_direction = "right"
            self.turn_coordinates.append({self.new_direction: self.segments[0].pos()})