import random
no=random.randint(1,10)
print(no)

print("Welcome to guess the number\n Guess the number between 1 to 10")
for enter in  range(10):
  enter=int(input("Enter the number: "))
  if(enter==no):
        print("You've won")
print("You've lost")