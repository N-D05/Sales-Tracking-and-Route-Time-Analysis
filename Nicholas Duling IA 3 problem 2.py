# shuttle time checker

route_num = 1
fastest_time = None
fastest_route = 0

more = "y"

while more == "y":
    while True:
        try:
            distance = float(input("Enter route " + str(route_num) + " distance (miles): "))
            speed = float(input("Enter route " + str(route_num) + " speed (miles/hour): "))
            if distance <= 0 or speed <= 0:
                print("Distance and speed must be greater than 0.")
            else:
                break
        except:
            print("Please enter numbers only.")

    time_minutes = (distance / speed) * 60
    print("Route time:", time_minutes, "minutes")

    if fastest_time == None or time_minutes < fastest_time:
        fastest_time = time_minutes
        fastest_route = route_num

    more = input("More routes (y/n)?: ")
    route_num = route_num + 1

print("Route", fastest_route, "is fastest;", round(fastest_time), "minutes")