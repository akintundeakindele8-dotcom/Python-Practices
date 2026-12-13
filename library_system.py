def add_a_book(add):
	new_book = input("What book do you want to put int the shelf: ")
	if new_book not in list_of_books:
		list_of_books.append(new_book)
		return (list_of_books)
	else:
		return ("Book already in list")
def remove_a_book(remove):
	new_book = input("What book do you want to remove from shelf: ")
	if new_book not in list_of_books:
		return ("Book not in list")
	else:
		list_of_books.remove(new_book)
		return (list_of_books)

list_of_books = []
	
add_or_remove_a_book = input("Do you want to add or remove a book or enter -1 to quit? ")
counter = 0
while add_or_remove_a_book != "-1":
	if add_or_remove_a_book == "add":
		print(add_a_book(add_or_remove_a_book))
		counter += 1
		
	if add_or_remove_a_book == "remove":
		print(remove_a_book(add_or_remove_a_book))
		counter += 1
	
	

	add_or_remove_a_book = input("Do you want to add or remove a book or enter -1 to quit? ")

