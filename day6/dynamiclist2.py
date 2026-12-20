def summation(values):
    print("values from summation function :" ,values)



def main():
    data = []

    size = int(input("enter no. of elements: "))
    print("plzz enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    summation(data)


if __name__ == "__main__":
    main()