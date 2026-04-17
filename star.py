import turtle
import datetime

    
def tur():
    turtle.Screen().bgcolor("yellow")
    star = turtle.Turtle()
    star.forward(100)
    for i in range(2):
        star.left(120)
        star.forward(100)
    star.penup()
    star.right(150)
    star.forward(50)
    
    star.pendown()
    star.right(90)
    star.forward(100)
    for i in range(3):
        star.right(120)
        star.forward(100)
    turtle.done()
    
tur()
print(datetime)