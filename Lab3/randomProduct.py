#Thomas Reece       9-19-2025
#Lab week 4 - this program calculates the product of two random numbers

import random

#function that assigns and calcuates random numbers
def Random_Product(a,b,c):
    product = 1
    for i in(a):
        num1 = random.randrange(b,c+1)
        product *= num1

    return product  

def main():
    num1 = int(input("What is the start number you want to use? "))
    num2 = int(input("What is the end number you want to use? "))
    iterate = input("how many numbers do you want to calcuate? ")
    answer = Random_Product(iterate,num1,num2)
    print("The answer is",answer)

if __name__ == '__main__':
    main()