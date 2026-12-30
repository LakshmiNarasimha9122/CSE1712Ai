import calendar

# Read month and year
year = int(input("Enter Year: "))
month = int(input("Enter Month: "))

# Generate calendar
print("\nCalendar:")
print(calendar.month(year, month))