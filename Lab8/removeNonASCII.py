def readFile(filename):
    context= ''
    for line in open(filename, 'r'):
        context+= line
    return context

def removeNonASCII(context):
    clean = ''
    for chr in context:
        if ord(chr) <= 128:
            clean += chr
        else:
            pass
    return clean

def newFile(clean,filename):
    filename += "_clean.txt"
    with open(filename, "w") as file:
        file.write(clean)
        print(f"New file Created! {filename}")


def main():
    choice = input("what file would you like? ")
    filename = (choice + '.txt')
    file = removeNonASCII(readFile(filename))
    newFile(file,choice)

     


if __name__ == '__main__':
    main()