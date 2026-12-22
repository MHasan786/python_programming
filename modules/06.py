# Ask the user for two dates and calculate the difference in days.

from datetime import datetime
from dateutil.relativedelta import relativedelta

date1 = input("Enter the first date (YYYY-MM-DD): ")
date2 = input("Enter the first date (YYYY-MM-DD): ")

d1 = datetime.strptime(date1, "%Y-%m-%d").date()
d2 = datetime.strptime(date2, "%Y-%m-%d").date()

diff = relativedelta(max(d1, d2),min(d1, d2))
print("\nDate Difference:")
print("Years: ", diff.years)
print("Months: ", diff.months)
print("Days: ", diff.days)