#Prompt the user for a lucky number. Print a message if the input is NOT an integer (Hint: check .isdigit() or handle signs).
lucky = input("Enter your lucky number: ")
 
try:
    number = int(lucky)
    print("Your lucky number is:", number)
except ValueError:
    print("That is not an integer!")
