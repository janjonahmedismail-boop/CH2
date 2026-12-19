#Prompt twice for an integer. Print the larger of the two numbers, or print a message indicating they are equal.
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
 
if num1 > num2:
    print("The larger number is:", num1)
elif num2 > num1:
    print("The larger number is:", num2)
else:
    print("Both numbers are equal.")
