def find_average(value, *args):
    numbers = (value,) + args
    return sum(numbers) / len(numbers)

print(find_average(2, 3))