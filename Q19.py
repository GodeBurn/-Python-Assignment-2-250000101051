# Q19: Demonstrate identity operators is and is not.


def main():
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    list3 = list1

    print(f"list1 = {list1}, list2 = {list2}, list3 = list1")

    print(f"list1 is list3     : {list1 is list3}")
    print(f"list1 is list2     : {list1 is list2}")
    print(f"list1 is not list2 : {list1 is not list2}")
    print(f"list1 == list2     : {list1 == list2}")


if __name__ == "__main__":
    main()

