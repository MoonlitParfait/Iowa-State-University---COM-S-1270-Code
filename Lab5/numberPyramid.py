#Thomas Reece       10-03-2025
#Lab week 5 - this program uses turtle to draw a regular tridecagon

def Num_Pyramid(integer):
    for i in range(integer):
        print("    ", i)

def main():
    integer = int(input("what number would you like to use? "))
    Num_Pyramid(integer)

if __name__ == '__main__':
    main()