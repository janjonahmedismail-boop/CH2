#Extend Exercise 1: if the entered value IS a valid integer, also print how many digits are in that number.
lucky = input("Enter your lucky number: ")
 
try:
    number = int(lucky)
    print("Your lucky number is:", number)
    print("Number of digits:", len(str(abs(number))))
except ValueError:
    print("That is not an integer!")
