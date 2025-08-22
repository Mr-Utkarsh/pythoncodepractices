#leap year
year = int(input("Enter any year = "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"Given year {year} is a leap year")
else:
    print(f"Given year {year} is not a leap year")