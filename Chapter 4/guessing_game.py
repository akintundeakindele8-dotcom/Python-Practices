import random	
def guessed_number():
	guessed_number = random.randrange(1, 1001)
	number = int(input("Guess a number: "))
	while number != guessed_number:
		if number < guessed_number:
			print("Too low, try again")
		else:
			print("Too high, try again")
		number = int(input("Guess a number: "))
	print("You won, Congrats")
	request = input("Do you want to play again: ")
	if request == "yes" or "Yes":
		guessed_number()
	else:
		print("Thanks for playing")
print(guessed_number())