import marvellouslist

def main():
    data = []

    size = int(input("enter no. of elements: "))
    print("plzz enter the elements:")

    for i in range(size):
        no = int(input())
        data.append(no)

    answer = marvellouslist.summation(data) 

    print("summation is :" , answer)
   
if __name__ == "__main__":
    main()