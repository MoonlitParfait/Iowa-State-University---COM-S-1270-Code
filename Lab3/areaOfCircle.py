#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the area of a circle 
#CITATION URL:https://www.cuemath.com/geometry/area-of-a-circle/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25


import math

def Circle(r):
    area = math.pi * (r ** 2) 
    return area

def main():
    radius = float(input("what is the radius of the circle? "))
    area =  Circle(radius)
    print('the area of the circle is', area)

if __name__ == '__main__':
    main()