age = int(input("enter the number : "))

if(age >= 0 and age <= 10):
    print("free")
elif(age >= 11 and age <= 40):
    print("ticket price :1000")
elif(age >= 41 and age <= 60):
    print("ticket price :700")
else:
    print("ticket price :500")