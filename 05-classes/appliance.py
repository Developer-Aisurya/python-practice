"""A simple Appliance class to practise classes and objects."""


class Appliance:
    """Represents a household appliance with a name and power in watts."""

    def __init__(self, naam, watt):
        # self.naam and self.watt belong to this particular object
        self.naam = naam
        self.watt = watt

    def current(self, voltage):
        """Return the current (amps) drawn at the given voltage."""
        return self.watt / voltage

    def info(self):
        """Return a short description such as 'Fan: 60 W'."""
        return f"{self.naam}: {self.watt} W"


fan = Appliance("Fan", 60)
tv = Appliance("TV", 100)
geyser = Appliance("Geyser", 1500)
bulb = Appliance("Bulb", 40)

appliances = [fan, tv, geyser, bulb]
for a in appliances:
    print(a.info())
