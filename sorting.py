number = [1,2,4,4,2]
index = 0
while index < len(number):
	if index == 0 or number[index] >= number[index - 1]:
		index += 1
	else:
		number[index], number[index - 1] = number[index - 1], number[index]
		index -= 1
print(number)