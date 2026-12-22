# Ask the user for two dates and calculate the difference in days.

from datetime import datetime

date1 = input("Enter the first date (YYYY-MM-DD): ")
date2 = input("Enter the first date (YYYY-MM-DD): ")

d1 = datetime.strptime(date1, "%Y-%m-%d")
d2 = datetime.strptime(date2, "%Y-%m-%d")

diff = abs((d2-d1).days)
print(diff)
