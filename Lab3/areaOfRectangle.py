#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the area of a rectangle
#CITATION URL: https://www.cuemath.com/measurement/area-of-rectangle/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25

def area(b,c):
    a = b*c 
    return a

def main():
    base = float(input("what is the base of the figure? "))
    height = float(input("what is the height of the figure? "))
    a = area(base,height)
    print("the area of your rectangle is:", a)

if __name__ == '__main__':
    main()