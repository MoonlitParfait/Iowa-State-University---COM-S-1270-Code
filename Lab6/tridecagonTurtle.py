#Thomas Reece       9-25-2025
#Lab week 4 - this program uses turtle to draw a regular tridecagon

import turtle



def Trideca(s,x,y,t):
    #CITATION URL:https://en.wikipedia.org/wiki/Tridecagon
    #CITATION Author: Unnamed
    #CITATION DATE POSTED: 9-21-25
    #CITATION DATE ACCESSED: 9-25-25
 
    t.penup()
    t.goto(x,y)
    t.pendown()
    for i in range(13):
        t.right(360/13)
        t.forward(s)

def main():
    s = float(input("how long is the sides? "))
    x = float(input("what is the X corandant? "))  
    y = float(input("what is the Y cordanant? "))
    t = turtle.Turtle()
    Trideca(s,x,y,t)

if __name__ == '__main__':
    main()
