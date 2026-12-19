#Ask the user to enter multiple numbers on one line separated by spaces. Split them into a list, loop through them, and display only numbers > 0.
numbers = input("Enter numbers separated by spaces: ").split()
 
for num in numbers:
    if float(num) > 0:
        print(num)
