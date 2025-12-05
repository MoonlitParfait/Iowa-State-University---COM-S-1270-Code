#Thomas Reece       9-12-2025
#Lab week 3 - this program calculates the final velocity of an object
#CITATION URL: https://www.bbc.co.uk/bitesize/articles/zhbtng8#z27hfdm
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-12-25

def Velocity(iv,a,t):
    fv = iv + (a*t)
    return fv

def main():
    inital_vel = float(input("what is the inital velocity? "))
    acceleration = float(input("what is the acceleration? "))
    time = float(input("how long was it going? "))
    fv = Velocity(inital_vel,acceleration,time)
    print("the final velocity is", fv) 

if __name__ == '__main__':
    main()