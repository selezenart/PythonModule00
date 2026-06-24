def fe_water_reminder():
    days = int(input("Days since last watering: "))
    print(days)
    msg = "Water the plats!" if days > 2 else "Plats are fine"
    print(msg)
