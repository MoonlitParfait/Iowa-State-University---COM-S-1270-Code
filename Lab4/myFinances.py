#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates the annual percentage rate of a loan
#CITATION URL:https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Calc_APR(fees,amount,interest,days):
    apr = (((interest + fees)/amount)/days) * 100
    print("Your APR is", apr)

#Thomas Reece       9-19-2025
#Lab week 3 - this program calculates compound interest
#CITATION URL:https://www.cuemath.com/commercial-math/compound-interest/
#CITATION Author: Unnamed
#CITATION DATE POSTED: UNKOWN
#CITATION DATE ACCESSED: 9-19-25

def Amount(prin,rate,num_com,time):
    acc = prin * (1+ (rate/100)/num_com)**(num_com*time)
    print("the amount you accrued is", acc)