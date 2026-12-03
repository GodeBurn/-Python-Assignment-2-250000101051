# Q26: Check whether a person is eligible to vote.


def main():
    try:
        age = int(input("Enter your age: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer age.")
        return

    if age < 0:
        print("Invalid input. Age cannot be negative.")
        return

    if age >= 18:
        print("You are eligible to vote.")
    else:
        print(f"You are not eligible to vote. Wait {18 - age} more year(s).")


if __name__ == "__main__":
    main()

