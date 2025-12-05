def Inputs(input_str):
    noAstrix = False
    while noAstrix:
       choice = [input_str]
       if input_str == '*':
        noAstrix = True
        break
    return choice

def main():
    input_str = input("what numbers do you want to use? use '*' when done ")
    Inputs(input_str)
    

if __name__ == '__main__':
    main()