# Q48: Demonstrate the else clause of a for loop.


def main():
    numbers = [10, 20, 30, 40, 50]
    try:
        target = int(input("Enter a number to search in [10, 20, 30, 40, 50]: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    for num in numbers:
        if num == target:
            print(f"{target} found in the list.")
            break
    else:
        print(f"{target} was not found in the list.")


if __name__ == "__main__":
    main()

