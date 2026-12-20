def area (PI = 3.14 , radius): # default arguments should be at the end so its a error
    result = None
    result = PI * radius * radius
    return result

def main():
    ans = area(10.5)
    print(ans)

    ans = area(10.5, 7.5)
    print(ans)  

    ans = area(PI= 7.5, radius = 10.5)
    print(ans)

if __name__ == "__main__":
    main()    