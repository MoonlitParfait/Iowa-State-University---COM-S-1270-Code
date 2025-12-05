#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the perimeter of a rectangle
#CITATION URL:https://www.cuemath.com/measurement/perimeter-of-a-rectangle/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25


def Perimeter(l,w):
    p = 2*(l + w)
    print("The perimeter is",p) 

def main():
    length = float(input("what is the length of the figure? "))
    width = float(input("what is the width of the figure? "))

    Perimeter(length,width)
if __name__ == '__main__':
    main()