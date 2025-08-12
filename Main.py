print("Enter the Number of Days:")
num=int(input())

year=int(num/365)
week=int((num%365)/7)
days=int((num%365)%7)

print("Total number of year(s):")
print(year)
print("Total number of week(s)")
print(week)
print("Total number of day(s):")
print(days)