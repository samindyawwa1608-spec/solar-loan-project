import csv

# ---------- 1. Constants ----------
panels = 8
panel_price = 400
battery_size = 5          # kWh
battery_price = 300       # $ per kWh
max_power = 3             # kW, max charge or discharge speed
efficiency = 0.9
buy_price = 0.20          # $ per kWh
sell_price = 0.05         # $ per kWh
annual_rate = 0.08
years = 10

# ---------- 2. Read the data ----------
solar = []
demand = []

with open("solar_data_30days.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        solar.append(float(row["solar_kW"]))
        demand.append(float(row["demand_kW"]))

# ---------- 3. Bill without a system ----------
total_demand = sum(demand)
bill_without = buy_price * total_demand

# ---------- 4. Battery simulation, hour by hour ----------
battery = 0.0             # battery level, starts empty
total_import = 0.0        # bought from the grid
total_export = 0.0        # sold to the grid
battery_levels = []       # saved so you can plot it later

for i in range(len(solar)):
    p_net = solar[i] - demand[i]

    if p_net > 0:
        # extra solar: charge the battery
        free_space = battery_size - battery
        charge = min(p_net, max_power, free_space)
        battery = battery + efficiency * charge
        total_export += p_net - charge
    else:
        # shortage: use the battery
        discharge = min(-p_net, max_power, battery)
        battery = battery - discharge
        total_import += -p_net - discharge

    battery_levels.append(battery)

# ---------- 5. Bill with the system ----------
bill_with = buy_price * total_import - sell_price * total_export

# ---------- 6. Loan ----------
cost = panels * panel_price + battery_size * battery_price
r = annual_rate / 12
n = years * 12
payment = cost * r / (1 - (1 + r) ** (-n))

# ---------- 7. Answer ----------
saving = bill_without - (payment + bill_with)

print("Energy used:", round(total_demand, 1), "kWh")
print("Bill without system: $", round(bill_without, 2))
print("Energy bought:", round(total_import, 1), "kWh")
print("Energy sold:", round(total_export, 1), "kWh")
print("Bill with system: $", round(bill_with, 2))
print("System cost: $", cost)
print("Loan payment: $", round(payment, 2))
print("Monthly saving: $", round(saving, 2))
import csv

# ---------- 1. Constants ----------
panel_price = 400
battery_price = 300
max_power = 3
efficiency = 0.9
buy_price = 0.20
sell_price = 0.05
annual_rate = 0.08
years = 10

# ---------- 2. Read the data (this data is for 8 panels) ----------
solar8 = []
demand = []

with open("solar_data_30days.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        solar8.append(float(row["solar_kW"]))
        demand.append(float(row["demand_kW"]))

bill_without = buy_price * sum(demand)

# ---------- 3. One function: monthly saving for any system ----------
def monthly_saving(panels, battery_size):
    battery = 0.0
    total_import = 0.0
    total_export = 0.0

    for i in range(len(solar8)):
        solar = solar8[i] * panels / 8        # scale the output to the number of panels
        p_net = solar - demand[i]

        if p_net > 0:
            charge = min(p_net, max_power, battery_size - battery)
            battery = battery + efficiency * charge
            total_export += p_net - charge
        else:
            discharge = min(-p_net, max_power, battery)
            battery = battery - discharge
            total_import += -p_net - discharge

    bill_with = buy_price * total_import - sell_price * total_export

    cost = panels * panel_price + battery_size * battery_price
    r = annual_rate / 12
    n = years * 12
    payment = cost * r / (1 - (1 + r) ** (-n))

    return bill_without - (payment + bill_with), payment

# ---------- 4. Try every combination ----------
best_saving = -1000
best_panels = 0
best_battery = 0
best_payment = 0

for panels in range(2, 21, 2):          # 2, 4, 6, ... 20 panels
    for battery_size in range(0, 11):   # 0, 1, 2, ... 10 kWh
        saving, payment = monthly_saving(panels, battery_size)
        print(panels, "panels,", battery_size, "kWh -> saving $", round(saving, 2))
        if saving > best_saving:
            best_saving = saving
            best_panels = panels
            best_battery = battery_size
            best_payment = payment

# ---------- 5. Best system ----------
print()
print("BEST SYSTEM")
print("Panels:", best_panels)
print("Battery:", best_battery, "kWh")
print("Loan payment: $", round(best_payment, 2))
print("Monthly saving: $", round(best_saving, 2))
