import arithemetic



def main():#ghar
    value1 = int(input("enter first number"))
    value2 = int(input("enter second number"))

    ans = arithemetic.addition(value1 , value2)
    print("addition is :", ans)

    ans =arithemetic.substraction(value1 , value2)
    print("substraction is :", ans)
    
if __name__ == "__main__": #starter
    main()