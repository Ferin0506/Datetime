from datetime import date, time, datetime

#Calling the Today
#Function of date class

today=date.today()
now=datetime.now()
print("The day today is", today)
print("\nThe exact date and time now is", now)

#Printing today's datetime components
print("\\nDate Components", today.year, today.month, today.day)