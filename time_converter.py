def time_converter(minute):
	time_in_second = minute * 60
	time_in_hour = minute / 60
	return time_in_second, time_in_hour

print("The time in seconds and hours is", time_converter(30), "repectively")
	