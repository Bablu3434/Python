
import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Heart Animation")

pen = turtle.Turtle()
pen.speed(0)
pen.color("red")
pen.hideturtle()

for i in range(360):
    x = 16 * math.sin(math.radians(i)) ** 3
    y = (13 * math.cos(math.radians(i))
         - 5 * math.cos(math.radians(2 * i))
         - 2 * math.cos(math.radians(3 * i))
         - math.cos(math.radians(4 * i)))

    pen.penup()
    pen.goto(x * 15, y * 15)
    pen.pendown()
    pen.dot(8)

turtle.done()
