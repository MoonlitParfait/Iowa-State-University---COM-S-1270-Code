#Thomas Reece       9-25-2025
#Lab week 4 - this program uses turtle to draw a regular tridecagon

def findLeapYear(year):
    if year % 4 == 0:
        leapYear = True
    
        if year % 100 == 0:
            leapYear = False

            if year % 400 == 0:
                leapYear = True
    else:
        leapYear = False
    
    if leapYear == True:
        print("yes")
    elif leapYear == False:
        print("no")

def main():
    year = int(input("what year would you like to check? "))
    findLeapYear(year)

if __name__ == '__main__':
    main()
    