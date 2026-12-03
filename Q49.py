# Q49: Demonstrate the else clause of a while loop.


def main():
    try:
        limit = int(input("Enter a positive limit to count up to: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if limit < 1:
        print("Invalid input. Limit must be at least 1.")
        return

    count = 1
    while count <= limit:
        print(f"Count: {count}")
        count += 1
    else:
        print("While loop completed normally without break.")


if __name__ == "__main__":
    main()

