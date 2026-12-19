#Upgrade Exercise 4 so it works even if the first number is bigger than the second (e.g., 15 and 10 still gives 75!).
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
 
low = min(num1, num2)
high = max(num1, num2)
 
total = 0
 
for i in range(low, high + 1):
    total += i
 
print("The sum is:", total)
