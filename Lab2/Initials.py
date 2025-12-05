from turtle import Turtle #Importing the Library
from random import random

t = Turtle() #instantiates objsect as t
t.color(0,0,0)
t.screen.bgcolor('green')
#Making the T
t.teleport(-200,30)
t.fillcolor('yellow')
t.begin_fill()
t.pendown() #Top of the T
t.forward(200)
t.right(90)
t.forward(40)
t.right(90)
t.forward(200)
t.right(90)
t.forward(40)
t.end_fill()
t.teleport(-100,-10) #Bottom of the T
t.begin_fill()
t.forward(-200)
t.right(90)
t.forward(40)
t.right(90)
t.forward(-200)
t.end_fill()

t.fillcolor('red')
#Making the R
t.teleport(100,-150) #Side of the R
t.begin_fill()
t.forward(-200)
t.right(90)
t.forward(40)
t.right(90)
t.forward(-200)
t.right(90)
t.forward(40)
t.end_fill()
t.teleport(60,10) #Top of the R
t.begin_fill()
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.end_fill()
t.teleport(90,85)#Hole in R
t.fillcolor('green')
t.begin_fill()
t.forward(50)
t.left(90)
t.forward(50)
t.left(90)
t.forward(50)
t.left(90)
t.forward(50)
t.end_fill()
t.teleport(100,10)#Diagonal Line in R
t.fillcolor('red')
t.begin_fill()
t.left(110)
t.forward(180)
t.left(70)
t.forward(35)
t.left(110)
t.forward(180)
t.left(70)
t.forward(36)
t.end_fill()


t.screen.mainloop()