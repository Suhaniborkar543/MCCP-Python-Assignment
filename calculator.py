def add(a, b):
    return a+b
def subtract(a, b):
    return a-b
def multiply(a, b):
    return a*b
def divide(a,b):
    if b == 0:
        return"cannot divide by zero"
    return a/b

while True:
    print("\n______SIMPLE CALCULATOR______")
    print("1.Add")
    print("2.subtract")
    print("3.multiply")
    print("4.divide")
    print("5.exit")

    choice=int(input("enter your choice:"))

    if choice == 5:
        print("Thank You")
        break

    elif choice in [1, 2, 3, 4]:
            n1=float(input("Enter the first number:"))
            n2=float(input("Enter the second number:"))

            if choice==1:
                    print("result:",add(n1,n2))

            elif choice==2:
                        print("result:",subtract(n1,n2))

            elif choice==3:
                    print("result:",multiply(n1,n2))

            elif choice==4:
                    print("result:",divide(n1,n2))

            else:
                  print("Invalid choice")





































































































































































































































































































                  

                


