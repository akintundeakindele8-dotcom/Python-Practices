number = int(input("Enter a number to find the square root: "))
for values in range(1, number):
	if number / values == values:
		print(values)