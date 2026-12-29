import math
from turtle import *

def heart_x(t):
    return 16 * math.sin(t)**3

def heart_y(t):
    return 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)

speed(0)
bgcolor("black")
color("red")
hideturtle()

for t in range(0, 360, 2):
    x = heart_x(math.radians(t)) * 15
    y = heart_y(math.radians(t)) * 15
    penup()
    goto(0, 0)
    pendown()
    goto(x, y)
begin_fill()
penup()
goto(0, 0)
pendown()
for t in range(0, 360):
    x = heart_x(math.radians(t)) * 15
    y = heart_y(math.radians(t)) * 15
    goto(x, y)
end_fill()

done()