# Sales 5 day traCker

while True:
    try:
        target = float(input("Enter total sales target: "))
        if target <= 0:
            print("Target must be greater than 0.")
        else:
            break
    except:
        print("Enter a number.")

total = 0

for day in range(1, 6):
    while True:
        try:
            sales = float(input("Enter day " + str(day) + " sales: "))
            if sales <= 0:
                print("Sales must be greater than 0.")
            else:
                break
        except:
            print("Enter a number.")

    total = total + sales
    percent = (total / target) * 100
    print("Cumulative sales:", total, "(", percent, "% )")