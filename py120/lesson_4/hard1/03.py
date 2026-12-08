"""
The designers of the vehicle management system now want to make an adjustment
for how the range of vehicles is calculated. For the seaborne vehicles, due to
prevailing ocean currents, they want to add an additional 10km of range even if
the vehicle is out of fuel.

Alter the code related to vehicles so that the range for autos and motorcycles
is still calculated as before, but for catamarans and motorboats, the range
method will return an additional 10km.
"""


class FueledVehicleMixin:
    def set_fuel_efficiency(self, kilometers_per_liter):
        self.fuel_efficiency = kilometers_per_liter

    def set_fuel_capacity(self, liters_of_fuel_capacity):
        self.fuel_capacity = liters_of_fuel_capacity

    def range(self):
        return self.fuel_capacity * self.fuel_efficiency


class WheeledVehicle(FueledVehicleMixin):
    def __init__(
        self, tire_list, kilometers_per_liter, liters_of_fuel_capacity
    ):
        self.tires = tire_list
        self.set_fuel_efficiency(kilometers_per_liter)
        self.set_fuel_capacity(liters_of_fuel_capacity)

    def tire_pressure(self, tire_index):
        return self.tires[tire_index]

    def inflate_tire(self, tire_index, pressure):
        self.tires[tire_index] = pressure


class Auto(WheeledVehicle):
    def __init__(self):
        # 4 tires with various tire pressures
        super().__init__([30, 30, 32, 32], 50, 25.0)


class Motorcycle(WheeledVehicle):
    def __init__(self):
        # 2 tires with various tire pressures
        super().__init__([20, 20], 80, 8.0)


class AquaticVehicle(FueledVehicleMixin):
    def __init__(
        self,
        number_propellers,
        number_hulls,
        kilometers_per_liter,
        liters_of_fuel_capacity,
    ):
        self.propellers = number_propellers
        self.hulls = number_hulls
        self.set_fuel_efficiency(kilometers_per_liter)
        self.set_fuel_capacity(liters_of_fuel_capacity)

    def range(self):
        return super().range() + 10


class Catamaran(AquaticVehicle):
    def __init__(self, number_propellers, number_hulls):
        super().__init__(number_propellers, number_hulls, 2, 850)


class Motorboat(AquaticVehicle):
    def __init__(self):
        # 1 prop, 1 hull
        super().__init__(1, 1, 1.8, 100)


subaru = Auto()
harley = Motorcycle()
outremer = Catamaran(2, 2)
bayliner = Motorboat()

for idx in range(len(subaru.tires)):
    print(f"Subaru Tire {idx + 1}: {subaru.tire_pressure(idx)} psi")
print(f"Subaru Fuel Capacity: {subaru.fuel_capacity} L")
print(f"Subaru Fuel Efficiency: {subaru.fuel_efficiency} km/L")
print(f"Subaru Range: {subaru.range()} km")

print()

for idx in range(len(harley.tires)):
    print(f"Harley Tire {idx + 1}: {harley.tire_pressure(idx)} psi")
print(f"Harley Fuel Capacity: {harley.fuel_capacity} L")
print(f"Harley Fuel Efficiency: {harley.fuel_efficiency} km/L")
print(f"Harley Range: {harley.range()} km")

print()

print(f"Outremer Hulls: {outremer.hulls}")
print(f"Outremer Props: {outremer.propellers}")
print(f"Outremer Fuel Capacity: {outremer.fuel_capacity} L")
print(f"Outremer Fuel Efficiency: {outremer.fuel_efficiency} km/L")
print(f"Outremer Range: {outremer.range()} km")

print()

print(f"Bayliner Hulls: {bayliner.hulls}")
print(f"Bayliner Props: {bayliner.propellers}")
print(f"Bayliner Fuel Capacity: {bayliner.fuel_capacity} L")
print(f"Bayliner Fuel Efficiency: {bayliner.fuel_efficiency} km/L")
print(f"Bayliner Range: {bayliner.range()} km")

print()

print("Let's inflate the Subaru's front tires to 32 psi.")
for idx in range(2):
    subaru.inflate_tire(idx, 32)

for idx in range(len(subaru.tires)):
    print(f"Subaru Tire {idx + 1}: {subaru.tire_pressure(idx)} psi")
