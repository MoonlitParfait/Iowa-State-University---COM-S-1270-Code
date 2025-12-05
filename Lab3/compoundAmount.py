#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates compound interest
#CITATION URL:https://www.cuemath.com/commercial-math/compound-interest/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Amount(prin,rate,num_com,time):
    acc = prin * (1+ (rate/100)/num_com)**(num_com*time)
    return acc

def main():
    prin = float(input("what is the principal? "))
    rate = float(input("what is the intrest rate? "))
    num_com = float(input("how many times did it compound? "))
    time = float(input("how long has it been? "))
    acc = Amount(prin,rate,num_com,time)
    print("the amount you accrued is", acc)

if __name__ == '__main__':
    main()