#swapping two variables
# x=12
# y=13

# temp=x
# x=y
# y=temp
# print("the value of x",x)
# print("the value of y",y)

#user input
# Taking input from user
# x = int(input("Enter first number (x): "))
# y = int(input("Enter second number (y): "))

# print(f"Before swapping: a = {x}, b = {y}")

# Swapping using a third variable
# temp = x
# x = y
# y = temp

# print(f"After swapping: a = {x}, b = {y}")

# without using third variable

# user input
# Taking input from user

x = int(input("Enter first number (x): "))
y = int(input("Enter second number (y): "))

print(f"Before swapping: a = {x}, b = {y}")

# Swapping without using third variable
x,y = y,x
print(f"After swapping: a = {x}, b = {y}")