level = int(input())
if level == 0:
    print("Empty Tank")
elif level >= 1 and level <= 25:
    print("Low Water")
elif level >= 26 and level <= 75:
    print("Medium Water")
elif level >= 76 and level <= 99:
    print("High Water")
else:
    print("Tank Full")
