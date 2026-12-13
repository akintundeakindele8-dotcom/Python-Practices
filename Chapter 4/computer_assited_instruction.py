import random	
def multipliation_question():
	value1 = random.randrange(1, 10)
	value2 = random.randrange(1, 10) 
	answer = value1 * value2
	number = 0
	while number != -1:	
		number = int(input(f'{value1} x {value2} = '))
		
		if number == -1:
			break
		if answer == number:
			print('Very good!')
		
		else:
			print('No, try again')
		
		
	
	
multipliation_question()