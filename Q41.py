# Q41: Print the pattern using nested loops: * / ** / *** / **** / *****.


def main():
    rows = 5
    for i in range(1, rows + 1):
        for _ in range(i):
            print("*", end="")
        print()


if __name__ == "__main__":
    main()

