import leapyear
def check(date, month, leapyear, year):
    if month < 1 or month > 12:
        return False
    if date < 1 or date > 31:
        return False
    if year < 1000 or year > 9999:
        return False
    if month == 2:
        if leapyear.is_leap_year(year):
            if month == 2 and date > 29:
                return False
    return True
print(check(15, 2, leapyear, 2020))
print(check(30, 2, leapyear, 2025))