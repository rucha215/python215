def main():
    data = []

    size = int(input("enter no. of elements: "))
    print("plzz enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    print("user enetered data: ", data)


if __name__ == "__main__":
    main()

# take the elements from the user and store it in the list
