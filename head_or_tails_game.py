import random
number_of_head = 0
number_of_tail = 0
for flips in range(20):
	face = random.randrange(1, 3)
	if face == 1:
		number_of_head += 1
	else:
		number_of_tail += 1
print(f'{"Faces"}{"Frequency":>10}')
print(f'{"Heads":>4}{number_of_head:>10}')
print(f'{"Tails":>4}{number_of_tail:>10}')





