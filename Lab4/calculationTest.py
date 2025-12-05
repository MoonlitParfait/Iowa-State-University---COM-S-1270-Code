#Thomas Reece       9-26-2025
#Lab week 5 - this program uses user input to achive a desired result

# Imports all relevent moduals
import myShapes
import myPhysics
import myOhmsLaw
import myFinances

def Shapes():
    sChoice = int(input("what would you like to do; [1]Area,[2]Perimeteter, [3]Area of a circle, [4]Circumference of a cicle "))
            
    if sChoice == 1:
        b = int(input("what is the length of the figure? "))
        c = int(input("what is the width of the figure? "))
        myShapes.area(b,c)
    elif sChoice == 2:
        l = int(input("what is the length of the figure? "))
        w = int(input("what is the width of the figure? "))
        myShapes.Perimeter(l,w)
    elif sChoice == 3:
        r = int(input("what is the radiss of the circle? "))
        myShapes.Circle(r)
    elif sChoice == 4:
        rad = int(input("what is the radius of the figure? "))
        myShapes.Per_Circle(rad)

def Physics():
    pChoice = int(input("what would you like to do; [1]Distance, [2]Final velocity "))
        
    if pChoice == 1:
        s = int(input("what is the speed of the object? "))
        t = int(input("how long has it been moving? "))
        myPhysics.Distance(s,t)
    elif pChoice == 2:
        iv = int(input("what is the inital velocity of the object? "))
        a = int(input("what is the acceleration? "))
        t = int(input("how long will it be accelerating? "))
        myPhysics.Velocity(iv,a,t)

def Ohms():
    oChoice = int(input("what would you like to do; [1]Voltage, [2]Resistance, [3]Current "))
            
    if oChoice == 1:
        cur = int(input("what is the current of the circut? "))
        res = int(input("what is the resistance of the circut? "))
        print("the voltage is", myOhmsLaw.Calculate_Volt(cur,res))
    elif oChoice == 2:
        volt = int(input("what is the voltage of the circut? "))
        cur = int (input("what is the current of the circut? "))
        print("the resistance is", myOhmsLaw.Calculate_Res(volt,cur))
    elif oChoice == 3:
        volt = int(input("what is the voltage of the circut? "))
        res = int(input("what is the resistance of the circut? "))
        print('the current is', myOhmsLaw.Calculate_Cur(volt,res))

def Finances():
    fChoice = int(input("what would you like to do; [1]Calculate APR, [2]Compound Interest "))
    if fChoice == 1:
        fees = int(input("what is the fees of the loan? "))
        amount = int(input("what is the amount owed? "))
        interest = int(input("what is the interest rate? "))
        days = int(input("how many days have you owed the loan? "))
        print('the APR is', myFinances.Calc_APR(fees,amount,interest,days))
    if fChoice == 2:
        prin = int(input("what is the principal? "))
        rate = int(input("what is the interest rate? "))
        num_com = int(input("what is the number of compounds? "))
        time = int(input("how many months has it been? "))
        print('the amount is', myFinances.Amount(prin,rate,num_com,time))

def main ():
    # The while loop runs while notQuit is True
    notQuit = True

    while notQuit:
        choice = (input("What program would you like to use; my[S]hapes, my[P]hysics, my[O]hmslaw, my[F]inances, [Q]uit: "))
        #if statement to evaluate user choice
    
        if choice == "S": #If the user chooses myShapes
           Shapes()
        elif choice == "P": #if the user chooses myPhysics
           Physics()

        elif choice == "O": #if the user chooses myOhmsLaw
            Ohms()

           
        elif choice == "F":
            Finances()
    
        elif choice == "Q":
            notQuit = False

        else:
            print("Please choose a valid option.")

if __name__ == '__main__':
    main()