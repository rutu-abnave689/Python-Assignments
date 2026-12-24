def ChkCharacter(Value):
    if Value in 'aeiouAEIOU':
        print("Character is Vowel")
    else:
        print("Character is Consonant")


def main():
    String1 = input("Enter a character: ")
    ChkCharacter(String1)


if __name__ == "__main__":
    main()