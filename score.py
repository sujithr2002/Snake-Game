from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.hideturtle()
        self.penup()
        self.score=0
        self.setpos(-20,320)
        self.drawScoreboard()
    def drawScoreboard(self):
        self.write(f"Your Score is {self.score} ",font=('Arial',20, 'normal'))
        
    def increaseScore(self):
        self.clear()
        self.score+=1
        self.drawScoreboard()