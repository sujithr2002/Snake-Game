from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.color('light green')
        self.shape('square')
        self.penup()
        self.refresh()
    def refresh(self):
        x=random.randrange(-330,330)
        y=random.randrange(-330,330)
        self.setpos(x,y)