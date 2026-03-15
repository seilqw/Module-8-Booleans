# Seil Tekinaeva
# 03/14/2026
# Problem 4
# This program takes a year as a parameter
# and returns True if it is a leap year and False if no

def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

print(is_leap_year(2024))   # True
print(is_leap_year(1900))   # False
print(is_leap_year(2000))   # True
print(is_leap_year(2023))   # False
