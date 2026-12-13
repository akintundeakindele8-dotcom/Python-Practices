import random
def play_game():
	guess_counter = 0
	guessed_number = random.randrange(1, 1001)
	number = int(input("Guess a number: "))
	
	while number != guessed_number:
		
		if guess_counter == 10:
			print("Its been 10 guesses nigga are you a dunce")

		guess_counter = guess_counter + 1
	

		if number < guessed_number:
			print("Too low try again")
		else:
			print("Too high try again")
		

		number = int(input("Guess a number: "))

	print("You won congrats")
	

	request = input("Do you want to play again: ")
	if request.lower() == "yes":
		play_game()
	elif request.lower() =="no":
		print("Thanks for playing")
print(play_game())
print(guess_counter)
		