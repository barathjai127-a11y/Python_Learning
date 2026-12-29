print("Welcome to the calculator")
print("=================================================================")
n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
operation=input("Enter the operation: ")
if(operation=='+'):
    print(n1 + n2)
elif(operation=='-'):
    print(n1-n2)
elif(operation=='*'):
    print(n1 * n2)
elif(operation=='/'):
    print(n1/n2)
elif(operation=='%'):
    print(n1%n1)
else:
    print("Enter the right operation")
