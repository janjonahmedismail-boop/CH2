#Ask the user for three integers: lower limit, higher limit, and step. Use range() to print numbers from low to high (inclusive) with that step.
low = int(input("Enter the lower limit: "))
high = int(input("Enter the higher limit: "))
step = int(input("Enter the step: "))
 
for i in range(low, high + 1, step):
    print(i)
