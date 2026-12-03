# Q45: Demonstrate the use of the break statement in a loop.


def main():
    try:
        stop_num = int(input("Enter a number from 1 to 10 to stop at: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if stop_num < 1 or stop_num > 10:
        print("Invalid input. Please enter a number between 1 and 10.")
        return

    print(f"Printing numbers until {stop_num} is reached:")
    for i in range(1, 11):
        if i == stop_num:
            print(f"Reached {stop_num}. Breaking out of the loop.")
            break
        print(i)


if __name__ == "__main__":
    main()

