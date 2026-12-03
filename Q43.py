# Q43: Print a multiplication table from 1 to 10 using nested loops.


def main():
    print("Multiplication Table (1 to 10):")
    for i in range(1, 11):
        for j in range(1, 11):
            print(f"{i * j:4}", end="")
        print()


if __name__ == "__main__":
    main()

