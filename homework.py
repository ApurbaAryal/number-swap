# Swap three numbers in a circular way

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Perform the swap
a, b, c = b, c, a

print("After swapping:", a, b, c)
