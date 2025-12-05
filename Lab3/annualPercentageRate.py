#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the annual percentage rate of a loan
#CITATION URL:https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calc_APR(fees,amount,interest,days):
    apr = (((interest + fees)/amount)/days) * 100
    return apr

def main():
    intrest = float(input("what is the intrest on the loan? "))
    fees= float(input("what is the amount in fees owed? "))
    days = float(input("how many days are on the loan? "))
    amount = float(input("how much was the loan? "))
    answer = Calc_APR(fees,amount,intrest,days)
    print("Your APR is", answer)

if __name__ == '__main__':
    main()