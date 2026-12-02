from turtle import Turtle, Screen
# from score import file_wr
from snake import Snake
from food import Food
from score import Scoreboard
import time

# SETUP

screen = Screen()
screen.setup(width=600,height=600)
screen.tracer(0)
screen.listen()

# SCORE

# score = file_wr(method="r")

# VARIABLES

wasKeyPressed = False
screen.title("Snake Game")

snake = Snake()
scoreboard = Scoreboard()
distance = snake.distance

# GAME

game_over = False
was_food_created = False
while not game_over:
    if snake.segments[0].xcor() > 280 or snake.segments[0].xcor() < -280:
        game_over = True
        scoreboard.save_highest_score()
    elif snake.segments[0].ycor() > 280 or snake.segments[0].ycor() < -280:
        game_over = True
        scoreboard.save_highest_score()
    
    if snake.collision_verifier():
        game_over = True
        scoreboard.save_highest_score()
    
    if not was_food_created:
        food = Food().location_randomizer()
        was_food_created = True
    else:
        s_head = snake.segments[0]
        if food.collision_verifier(s_head, food):
            scoreboard.update_score()
            food.location_randomizer()
            snake.add_snake_segment()
        
    screen.onkeypress(snake.goUp, "w")
    screen.onkeypress(snake.goLeft, "a")
    screen.onkeypress(snake.goDown, "s")
    screen.onkeypress(snake.goRight, "d")
    
    snake.turn_coordinates.append({snake.new_direction: snake.segments[0].pos()})
    last_position = snake.turn_coordinates[-1][snake.new_direction]
    
    for segment in snake.segments:
        
        if segment.pos() == last_position:
            
            match snake.new_direction:
                case "up":
                    segment.setposition((segment.xcor(), segment.ycor() + distance))
                case "down":
                    segment.setposition((segment.xcor(), segment.ycor() - distance))
                case "left":
                    segment.setposition((segment.xcor() - distance, segment.ycor()))
                case "right":
                    segment.setposition((segment.xcor() + distance, segment.ycor()))
                    
        else:
            new_position = segment.pos()  
            segment.setposition(last_position)
            last_position = new_position
            
    turn_coordinates = []
            
    screen.update()
    time.sleep(0.25)
    
sys = Turtle()
sys.penup()
sys.hideturtle()
sys.goto(0,0)
sys.pendown()
sys.write("GAME OVER", align="center", font=("Arial", 24, "bold"))
sys.penup()

screen.exitonclick()