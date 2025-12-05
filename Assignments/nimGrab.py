# make a list for board
#compuer and huuman players 1 & 2 funcions 
# menu

#Thomas Reece      10-08-2025
#Lab week 6 - this program uses turtle to draw a regular tridecagon

import random

#List for the game board
Board  = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1] 

def Computer():
   #prompt for the user to choose howmany they want to take
    if len(Board) > 3:
        take = random.randint(1,3)
       
    #if the user's choice exceeds the length of the board
    elif len(Board) < 4  and len(Board) > 1:
        take = random.randint(1,len(Board) - 1)
    
    elif len(Board) == 1:
        take = 1
   
   #if the user chooses '1'
    if take == 1:
       del Board[-1]
    
    #if the user chooses '2'
    if take == 2:
        del Board[-1]
        del Board[-1]
    
    #if the user chooses '3'
    if take == 3:
        del Board[-1]
        del Board[-1]
        del Board[-1]
   

    
    print('Computer takes', take)
    print(Board)

def Player1():
    #prompt for the user to choose howmany they want to take
    take = int(input('P1 : how many would you like to take, 1-3? ')) 
   
   #if the user chooses '1'
    if take == 1:
       del Board[-1]
    
    #if the user chooses '2'
    elif take == 2:
        del Board[-1]
        del Board[-1]
    
    #if the user chooses '3'
    elif take == 3:
        del Board[-1]
        del Board[-1]
        del Board[-1]
    
    else:
        print('Please choose a valid option')

    
    print(Board)
    

    


def Player2():
 #prompt for the user to choose howmany they want to take
    take = int(input('P2 : how many would you like to take, 1-3? ')) 
   
   #if the user chooses '1'
    if take == 1:
       del Board[-1]
    
    #if the user chooses '2'
    elif take == 2:
        del Board[-1]
        del Board[-1]
    
    #if the user chooses '3'
    elif take == 3:
        del Board[-1]
        del Board[-1]
        del Board[-1]
   
    else:
        print('Please choose a valid option')

def main():
    quit = False
    gameOver = False
   
    while not quit:
        menu_prompt = input("do you want to [p]lay, read the [r]ules, or [q]uit? ")
        if menu_prompt == 'p': # if the player chooses 'p'
        
            choice = input("do you want to play against a [c]omputer, or a [h]uman? ")
            
            if choice == 'c':
                while not gameOver:
                    print(Board)
                    Computer()

                    if len(Board)!= 0: 
                        Player1()
                    if len(Board) == 0 and not gameOver:
                        print('Game Over! Thanks for playing!')
                        gameOver = True
                        quit = True  
            
            if choice == 'h':
                while not gameOver:
                    print(Board)
                    Player1()

                    if len(Board)!= 0: 
                        Player2()
                    if len(Board) == 0 and not gameOver:
                        print('Game Over! Thanks for playing!')
                        gameOver = True
                        quit = True
            
            

        
        if menu_prompt== 'r': # if the user chooses 'r'
            print("The goal of the game is to take items from a row of items and to avoid being the player who takes "
            "the very last one")
            
        
        if menu_prompt== 'q': # if the user chooses 'r'
            print("Goodbye")
            quit = True


if __name__ == '__main__':
    main()
    