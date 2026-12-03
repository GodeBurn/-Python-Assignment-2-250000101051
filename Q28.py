# Q28: Check whether a character is a vowel or consonant.


def main():
    char = input("Enter a single alphabet character: ").strip()

    if len(char) != 1 or not char.isalpha():
        print("Invalid input. Please enter a single alphabet character.")
        return

    if char.lower() in "aeiou":
        print(f"'{char}' is a Vowel.")
    else:
        print(f"'{char}' is a Consonant.")


if __name__ == "__main__":
    main()

