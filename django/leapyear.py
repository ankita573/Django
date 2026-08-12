def is_leap_year(year2004):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
year = int(input("Enter a year: "))
print(is_leap_year(year))

