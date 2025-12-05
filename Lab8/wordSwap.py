import random

def main():
    userString = input("What words would you like to swap? ")

    swap = userString.split()

    swappedWords = list(set(swap))
    word_dict = {}
    for word in swappedWords:
        word_dict[word] = random.choice(swap)

    print("your words are being swapped... ")
    for key, value in word_dict.items():
        print(f"'{key}': '{value}'")

    swappedStr = ' '.join([word_dict[word] for word in swap])
    print("Here you go! ")
    print(swappedStr)


if __name__ == "__main__":
    main()