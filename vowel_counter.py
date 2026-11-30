word = input(Enter any word)
	vowel_counter = 0
	vowel = 'aeiou'
	repeated_vowel = ""
	for char in word:
		for letter in vowel:
			if char == letter :
				if letter not in repeated_vowel:
					repeated_vowel += char
					continue
				vowel_counter += 1
			
	print(vowel_counter )