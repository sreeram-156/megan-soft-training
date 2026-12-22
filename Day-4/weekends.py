a = list(range(1, 31))
weekends = a[5::7] + a[6::7]
weekends.sort()
print(weekends)