#Thomas Reece      10-16-2025
#Lab week 6 - this program uses functions to check for palindromes


import reverseString

def palindromeCheckV1(string):
    nstring = reverseString.reverseStringV2(string)
    if nstring == string:
        print("v1: This is a palindrome! ")
    
    else:
        print("v1: this is not a palindrome. ")

def palindromeCheckV2(string):
    leftindex = 0  
    index = len(string) - 1
    notPalindrome = False
    while leftindex < index:
       
        if string[leftindex] != string[index]:
            print("v2: this is not a palindrome. ")
            notPalindrome = True
            break
        leftindex += 1
        index -= 1
    
    if notPalindrome == False:
        print('v2: this is a plaindrome.')
        
    

    

def main():
    string = input("what string would you like to check? ")
    palindromeCheckV1(string)
    palindromeCheckV2(string)


if __name__ == '__main__':
    main()