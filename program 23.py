hours = 4
if hours <= 2:
    total = hours * 30
elif hours <= 5:
    total = 2 * 30 + (hours - 2) * 50
else:
    total = 2 * 30 + 3 * 50 + (hours - 5) * 40
print(total)
