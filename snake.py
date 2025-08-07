from turtle import Turtle
START_POSITIONS=[(0,0),(-20,0),(-40,0)]

class Snake:
    def __init__(self):
        self.segments=[]
        self.drawSnake()
        self.head=self.segments[0]
        self.head.color('red')
    def drawSnake(self):
        for pos in START_POSITIONS:
            t=Turtle()
            t.color('white')
            t.shape('square')
            t.penup()
            t.setpos(pos)
            self.segments.append(t)
        
            
    def moveSnake(self):
        for i in range(len(self.segments)-1,0,-1):
            previous_segment=self.segments[i-1]
            xcor_previous=previous_segment.xcor()
            ycor_previous=previous_segment.ycor()
            current_segment=self.segments[i]
            current_segment.setpos(xcor_previous,ycor_previous)
        self.segments[0].forward(20)
    
    def moveUp(self):
        if self.head.heading() !=270:
            self.head.setheading(90)
    def moveDown(self):
        if self.head.heading() !=90:
            self.head.setheading(270)
    def moveRight(self):
        if self.head.heading() !=180:
            self.head.setheading(0)
    def moveLeft(self):
        if self.head.heading() !=0:
            self.head.setheading(180)
    def collided(self,food):
        if food.distance(self.head)<=20:
            return True
        return False
    def addSegment(self):
        t=Turtle()
        t.color('white')
        t.shape('square')
        t.penup()
        x=self.segments[-1].xcor()
        y=self.segments[-1].ycor()
        t.setpos(x,y)
        self.segments.append(t)
    def collidedWithWall(self):
        x=self.head.xcor()
        y=self.head.ycor()
        if x<=-340 or x>340 or y<=-340 or y>340:
            return True
        return False
    def collidedWithBody(self):
        for i in range(2,len(self.segments)):
            if self.head.distance(self.segments[i])<20:
                return True
        return False