def calculate_bill(units):
    if units <= 100:
        return units * 3
    elif units <= 200:
        return 100 * 3 + (units - 100) * 4
    else:
        return 100 * 3 + 100 * 4 + (units - 200) * 5


class Appliance:
    def __init__(self, naam, watt):
        self.naam = naam
        self.watt = watt

    def daily_units(self, hours):
        return self.watt * hours / 1000


fan = Appliance("Fan", 60)
tv = Appliance("TV", 100)
geyser = Appliance("Geyser", 1500)
bulb = Appliance("Bulb", 40)

appliances = [fan, tv, geyser, bulb]
hours = {"Fan": 8, "TV": 4, "Geyser": 1, "Bulb": 6}
total_daily = 0

for a in appliances:
    print(f"{a.daily_units(hours[a.naam])} unit")
    total_daily = total_daily + a.daily_units(hours[a.naam])

monthly_units = round((total_daily * 30), 2)
monthly_bill = round(calculate_bill(monthly_units), 2)
print(f"Mahine ke unit: {monthly_units}, Bill: ₹{monthly_bill}")
