# Q25: Check whether a given year is a leap year.


def main():
    try:
        year = int(input("Enter a year: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer year.")
        return

    if year <= 0:
        print("Invalid input. Year must be a positive integer.")
        return

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a Leap Year.")
    else:
        print(f"{year} is not a Leap Year.")


if __name__ == "__main__":
    main()

