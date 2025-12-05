#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the voltage of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Volt(cur,res):
    volt = cur * res
    return volt
    

#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the resistance of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Res(volt,cur):
    res = volt / cur
    return res

#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the current of a circut
#CITATION URL:https://study.com/academy/lesson/what-is-voltage-definition-units.html
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calculate_Cur(volt,res):
    cur = volt / res
    return cur