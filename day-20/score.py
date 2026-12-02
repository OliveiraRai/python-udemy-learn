import json
from pathlib import Path
from turtle import Turtle
    
class Scoreboard(Turtle):
    def __init__(self):
        self.file_path = Path(__file__).parent / "data.json"
        
        with open(self.file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()
        
            if not content:
                content = {"high_score": 0}
                
            file.seek(0)
            data = json.load(file)
        
        super().__init__()
        self.penup()
        self.hideturtle()
        self.score = 0
        self.high_score = data["high_score"]
        self.goto(-100, 260)
        self.pendown()
        self.write(f"SCORE: {self.score}", align="center", font=("courier", 15, "normal"))
        self.penup()
        self.goto(100, 260)
        self.pendown()
        self.write(f"HIGHEST SCORE: {self.high_score}", align="center", font=("courier", 15, "normal"))
        self.penup()
        
    def update_score(self):
        self.score += 1
        self.clear()
        self.goto(-100, 260)
        self.pendown()
        self.write(f"SCORE: {self.score}", align="center", font=("courier", 15, "normal"))
        self.penup()
        self.goto(100, 260)
        self.pendown()
        self.write(f"HIGHEST SCORE: {self.high_score}", align="center", font=("courier", 15, "normal"))
        self.penup()
        
    def save_highest_score(self):
        if self.score > self.high_score:
            with open(self.file_path, "w") as file:
                data = {"high_score": self.score}
                json_str = json.dumps(data)
                file.write(json_str)
        