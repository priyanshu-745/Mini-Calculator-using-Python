inp1=int(input("Enter first number:"))
inp2=int(input("Enter second number:"))


def menu():
    while True:
        print("Press 1 for Addition:")
        print("Press 2 for Subtraction:")
        print("Press 3 for Multiplication:")
        print("Press 4 for Division:")
        print("Press 5 for Exit:")

        choice=int(input("Enter the operation you want to perform:"))


        if choice==1:
            print(inp1+inp2)
        elif choice==2:
            print(inp1-inp2)
        elif choice==3:
            print(inp1*inp2)
        elif choice==4:
            print(inp1/inp2)
        elif choice==5:
            print("Thankyou for using Priyanshu's Mini Calculator")
            break
        else:
            print("Invalid Choice! Please Try Again")

menu()

