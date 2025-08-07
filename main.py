from turtle import Screen
from snake import Snake
from food import Food
from score import ScoreBoard
import time
screen=Screen()
screen.tracer(0)
screen.bgcolor('black')
screen.setup(height=700,width=700)
snake=Snake()

screen.listen()
screen.onkeypress(key='Up',fun=snake.moveUp)
screen.onkeypress(key='Down',fun=snake.moveDown)
screen.onkeypress(key='Right',fun=snake.moveRight)
screen.onkeypress(key='Left',fun=snake.moveLeft)

food=Food()

score=ScoreBoard()
game_is_onn=True
while game_is_onn:
    screen.update()
    snake.moveSnake()
    time.sleep(0.1)
    if snake.collided(food):
        food.refresh()
        snake.addSegment()
        score.increaseScore()
    if snake.collidedWithWall():
        game_is_onn=False
    if snake.collidedWithBody():
        game_is_onn=False
    
        
        

screen.exitonclick()