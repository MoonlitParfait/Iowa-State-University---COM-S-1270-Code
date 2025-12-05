#Thomas Reece      10-10-2025
#Lab week 6 - this program uses user input to reverse a string

def reverseStringV1(string):
   rstring = string[-1::-1]
   return rstring

def reverseStringV2(string):
    rstring = ''.join(reversed(string))
    return rstring

def reverseStringV3(string):
    rstring = ''

    for ch in range(len(string)):
        rstring += string[-(ch+1)]
    
    return rstring

def reverseStringV4(string):
    rstring = ''

    for ch in (string):
        rstring = ch + rstring
    
    return rstring

def reverseStringV5(string):
    rstring = ""
    index = len(string) - 1

    while index >= 0:
        rstring += string[index]
        index -= 1

    return rstring

def main():
    
    string = input("what would you like to reverse? ")
    
    print("v1:",reverseStringV1(string))
    print("v2:",reverseStringV2(string))
    print("v3:",reverseStringV3(string))
    print("v4:",reverseStringV4(string))
    print("v5:",reverseStringV5(string))


if __name__ == '__main__':
    main()