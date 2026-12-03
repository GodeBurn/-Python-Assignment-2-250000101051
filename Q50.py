# Q50: Print the pattern using nested loops: ***** / **** / *** / ** / *.


def main():
    rows = 5
    for i in range(rows, 0, -1):
        for _ in range(i):
            print("*", end="")
        print()


if __name__ == "__main__":
    main()

