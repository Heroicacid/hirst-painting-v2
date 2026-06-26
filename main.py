import turtle
# import colorgram
# colors = colorgram.extract("image.jpg", 30)
# color_list = []
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     color_list.append((r, g, b))
# print(color_list)
import random
from turtle import Screen, Turtle

turtle.colormode(255)

color_list = [(229, 222, 210), (223, 159, 80), (39, 107, 149), (118, 164, 192), (150, 63, 88), (207, 134, 157),
              (180, 160, 35), (28, 133, 96), (213, 86, 59), (120, 181, 152), (164, 80, 52), (200, 84, 111),
              (208, 225, 215), (143, 31, 40), (54, 167, 135), (232, 198, 110), (201, 219, 227), (229, 206, 214),
              (6, 109, 90), (41, 160, 185), (117, 114, 163), (238, 159, 174), (30, 62, 112), (153, 211, 199),
              (235, 169, 158), (26, 64, 57), (125, 38, 35), (28, 58, 84), (150, 208, 217), (69, 39, 50)]


dana = Turtle()
dana.hideturtle()
dana.speed("fast")
dana.penup()
dana.setpos(-300, -300)

def walk():
    for _ in range(10):
        dana.dot(20, random.choice(color_list))
        dana.forward(50)

for _ in range(10):
    walk()
    dana.setpos(-300, dana.ycor() + 50)










screen = Screen()
screen.exitonclick()
