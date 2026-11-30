def reverse_letter(word):
	reversed_word = " "
	for char in word:
		reversed_word = char + reversed_word
	return reversed_word

print(reverse_letter("ward"))