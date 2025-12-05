#Thomas Reece      10-10-2025
#Lab week 6 - this program uses turtle to draw a regular tridecagon multiple times at random points

#CITATION URL:https://runestone.academy/ns/books/published/iowastateuniversity_thinkcspy_fall25/Strings/TurtlesandStringsandLSystems.html
#CITATION Author: Brad Miller, David Ranum
#CITATION DATE POSTED: 2014
#CITATION DATE ACCESSED: 10-10-25

import turtle
import tridecagonTurtle
import random

def createLSystem(numIters,axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString

    return endString

def processString(oldStr):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch)

    return newstr

def applyRules(ch):
    newstr = ""
    if ch == 'F':
        newstr = 'F-F+T+F-FP'   # Rule 1
    else:
        newstr = ch    # no rules apply so keep the character

    return newstr

def drawLsystem(aTurtle, instructions, angle, distance):
   
    for cmd in instructions:
        if cmd == 'F':
            aTurtle.forward(distance)

        elif cmd == 'B':
            aTurtle.backward(distance)

        elif cmd == '+':
            aTurtle.right(angle)

        elif cmd == '-':
            aTurtle.left(angle)
        
        elif cmd == 'P':
            aTurtle.teleport(random.randrange(-300,300), random.randrange(-300,300))
        
        elif cmd == 'T':
            tridecagonTurtle.Trideca(distance,random.randrange(-300,300), random.randrange(-300,300),aTurtle)

def main():
    inst = createLSystem(4,'F')   # create the string
    print(inst)
    t = turtle.Turtle()            # create the turtle
    wn = turtle.Screen()

    t.up()
    t.back(200)
    t.down()
    t.speed(9)
    drawLsystem(t, inst, 60, 5)   # draw the picture
                                  # angle 60, segment length 5
    wn.exitonclick()

main()