#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the current of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Cur(volt,res):
    cur = volt / res
    return cur

def main():
    voltage = int(input("what is the voltage of the circut? "))
    resistance = int(input("what is the resistance of the circut? "))
    answer = Calculate_Cur(voltage,resistance)
    print("the answer is",answer)

if __name__ == '__main__':
    main()