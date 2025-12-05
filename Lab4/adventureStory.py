#Thomas Reece       9-30-2025
#Lab week 5 - this program uses user input to write an interactive story

def main ():
   end = False
   choice =  input("welcome to the Adventure Story! where would you like to start? The [river]? Or the [forest]? ")
   while not end:
      
        if choice.lower() == 'forest': #if the user chooses 'forest'
            fchoice = input("you travel trhough the forest until you arrive at a fork in the path. "
            "which way do you want to go? [left] or [right] ")
            if fchoice.lower() == 'left':#if the user chooses 'left'
                lchoice = input("you arrive in a dark part of the forest. do you keep going? [y] [n] ")
                if lchoice.lower() == 'y':
                    print("you find a big mansion that you decide to live in! ")
                    end = True
                if lchoice.lower() == 'n':
                    print("you feel like you missed an oppertunity and decide to go home. ")
                    end = True
      
            if fchoice.lower() == 'right':
                richoice = input("you come to a large clearing in the forest with a large boulder. sit on the bolder? "
                "[y] [n]")
                if richoice.lower() == 'y':
                    print("when you sit on the boulder you marvel at the calm of the forest and achive inner peace.")
                    end = True
                if richoice.lower() == 'n':
                    print("you feel like you missed an oppertunity and decide to go home. ")
                    end = True

        if choice.lower() == 'river': #if the user chooses 'river'
            print("you find yourself by a quickly rushing river." )
            rchoice = input("Where would you like to go? [upstream] or [downstream]? ") 
            if rchoice.lower() == 'upstream': #if the user chooses 'upstream'
                uchoice = input("after traveling upstream for a while you find a waterfall. would you like to investigate? "
                "[y] [n] ")
                if uchoice.lower() == 'y':
                    print("you found a hidden treasure chest in the water! you take this home and live in luxury for the "
                    "rest of your life.")
                    end = True
                if uchoice.lower() == 'n':
                     print("you feel like you missed an oppertunity and decide to go home. ")
                     end = True

            if rchoice.lower() == 'downstream': #if the user chooses 'downstream'
                dchoice = input("after traveling downstream for a while you find a lake! would you like to fish? "
                "[y] [n] ")
                if dchoice.lower() == 'y':
                    print("you catch a magic fish! it grants your wishes and you live in comfort for the rest of " \
                    "your life.")
                    end = True
                if dchoice.lower() == 'n':
                    print("you feel like you missed an oppertunity and decide to go home. ")
                    end = True

if __name__ == '__main__':
    main()