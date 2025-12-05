#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the resistance of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Res(volt,cur):
    res = volt / cur
    return res

def main():
    voltage = int(input("what is the voltage of the circut? "))
    current = int(input("what is the current of the circut? "))
    answer = Calculate_Res(voltage,current)
    print("the voltage is", answer)

if __name__ == '__main__':
    main()