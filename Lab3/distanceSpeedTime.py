#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the distance if given speed and time
#CITATION URL: https://www.bbc.co.uk/bitesize/articles/zhbtng8#z27hfdm
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25


def Distance(s,t):
    d = s * t
    return d

def main():
    speed = float(input("what is the speed of the object? "))
    time = float(input("how many minutes was it going that speed? "))
    d =  Distance(speed,time)
    print("the distance traveled is",d) 

if __name__ == '__main__':
    main()