# Q42: Print the number pattern using nested loops: 1 / 12 / 123 / 1234 / 12345.


def main():
    rows = 5
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()


if __name__ == "__main__":
    main()

