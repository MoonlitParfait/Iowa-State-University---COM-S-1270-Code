#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the voltage of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Volt(cur,res):
    volt = cur * res
    return volt

def main():
    current = int(input("what is the current of the circut? "))
    resistence = int(input("what is the resistence of the circut? "))
    answer = Calculate_Volt(current,resistence)
    print("the voltage is",answer)


if __name__ == '__main__':
    main()