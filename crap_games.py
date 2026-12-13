import random
def roll_of_die():
	die1 = random.randrange(1, 7)
	die2 = random.randrange(1, 7)
	return(die1, die2)
def display_dice(dice):
	die1, die2 = dice
	print(f'The sum of die rolled {die1} + {die2} = {sum(dice)}')
display_dice(roll_of_die())
sum_of_die_values = sum(roll_of_die())

if sum_of_die_values in (7, 12, 4):
	game_status = 'Won'
elif sum_of_die_values in (2, 3, 12):
	game_status = 'Lost'
else:
	game_status = 'Continue'
	my_point = sum_of_die_values
	print('Point is', my_point)
while game_status == 'Continue':
	display_dice(roll_of_die())
	sum_of_die_values = sum(roll_of_die())
	
	if sum_of_die_values == my_point:
		game_status = 'Won'
	elif sum_of_die_values == 7:
		game_status = 'Lost'
if game_status == 'Won':
	print('Player won')
else:
	print('Player lost')


