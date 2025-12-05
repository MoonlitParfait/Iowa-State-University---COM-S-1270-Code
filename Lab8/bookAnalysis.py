

import removeNonASCII as noAscii

def removeNonASCII(filename):
    temp = noAscii.get_file_content(filename + ".txt")
    characters = noAscii.remove_non_ascii(temp).split()
    count = {}
    for word in characters:
        word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
        word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
        word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
        word = word.replace(']', '').replace(';', '')
        word = word.lower()
        if word.isalpha():
            if word in count:
                count[word] = count[word] + 1
            else:
                count[word] = 1
    keys = list(count.keys())
    keys.sort()
    out = open(f'{filename}_Analysis.txt', 'w')
    for word in keys:
        out.write(word + " " + str(count[word]))
        out.write('\n')

def main():
    filename = input("please provide a file name: ")
    removeNonASCII(filename)
    
if __name__ == "__main__":
    main()