#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the circumference of a circle
#CITATION URL:https://www.cuemath.com/geometry/circumference-of-a-circle/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25

import math

def Circle(rad):
    circumference = 2 * math.pi * rad
    return circumference
    
def main():
    radius = float(input("what is the radius of the circle? "))
    circumference = Circle(radius)
    print("the circumference is", circumference) 

if __name__ == '__main__':
    main()