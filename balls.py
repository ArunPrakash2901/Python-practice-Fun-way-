import random as rand
import math
import turtle as t
from turtle import *
import tkinter as tk
from tkinter.ttk import *

radius = 300
# Main application window
root = tk.Tk()
root.title("Ball in a Circle")

btn = Button(root, text = "Stop",
             command = root.destroy)

btn.pack(side = "top")

C = tk.Canvas(root, width=1000, height=1000)
C.pack()

screen = TurtleScreen(C)
screen.bgcolor("black")
ball = RawTurtle(screen)

# Shape of the ball
ball.shape(name = "circle")
# Size of the ball
ball.shapesize(1.5, 1.5, 3)
ball.pencolor("red")


# Cicular boudary
def boundary():
    ball.ht()
    ball.up()
    ball.goto(0,-300)
    ball.down()
    ball.circle(radius)
    

def ini_ball_pos(radius:int):
    """
    1.Pick random direction.
    2.Pick random distance, i.e., random point inside the circle.
    3.Use Trig to get the cartesian coordinates of the random points
    """
    #Random angle
    theta = rand.uniform(0,2 * math.pi)
    #Random radius - use sqrt for uniform distribution
    # Consider a radi<radius of the big circle to have the boundaries of the ball inside the circle.
    rad = radius - 5
    r = radius * math.sqrt(rand.uniform(0,1))


    #To cartesian coordinates
    x = r * math.cos(theta)
    y = r * math.sin(theta)

    return x, y 

def distance(x:float, y:float, theta:float, radius:int):
    """
    Equation to find the distance for every instances ball's coordinates
    """
    
    dist_x, dist_y = -(x * math.cos(theta) + y * math.sin(theta)) + math.sqrt(((x * math.cos(theta) + y * math.sin(theta))**2 - (x**2 + y**2 - radius**2)))



def setup():
    boundary()
    posx_rand, posy_rand = ini_ball_pos(radius)
    ball.up()
    ball.goto(posx_rand, posy_rand)
    ball.st()


def main():
    setup()


if __name__ == '__main__':
    main()
    root.mainloop()
