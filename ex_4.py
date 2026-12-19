#Prompt twice for an integer (e.g., 10 and 15). Calculate and print the sum of all integers between them inclusively (10+11+12+13+14+15 = 75).
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
 
total = 0
 
for i in range(min(num1, num2), max(num1, num2) + 1):
    total += i
 
print("The sum is:", total)
