def seconds_since_midnight(hours, mins, secs):
	hours_in_secs = hours * 3600
	mins_in_secs = mins * 60
	return  hours_in_secs +  mins_in_secs + secs
print(seconds_since_midnight(13, 30, 45))