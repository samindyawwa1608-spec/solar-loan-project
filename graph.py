import csv
import matplotlib.pyplot as plt
from collections import defaultdict

# Read and average my file (30-day average)
solar_by_hour = defaultdict(list)
demand_by_hour = defaultdict(list)

with open(r"C:\Users\samin\OneDrive\Desktop\python\solar_data_30days.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        h = int(row['hour'])
        solar_by_hour[h].append(float(row['solar_kW']))
        demand_by_hour[h].append(float(row['demand_kW']))

hour = sorted(solar_by_hour.keys())
solar_kW = [sum(solar_by_hour[h]) / len(solar_by_hour[h]) for h in hour]
demand_kW = [sum(demand_by_hour[h]) / len(demand_by_hour[h]) for h in hour]


plt.figure(figsize=(10, 5.5))

#  thick lines 
plt.plot(hour, solar_kW, color='#E69100', linewidth=2.5, label='Solar production')
plt.plot(hour, demand_kW, color='#1F6EB2', linewidth=2.5, label='Family demand')

# Orange fill - Extra solar
plt.fill_between(hour, solar_kW, demand_kW,
                 where=[s >= d for s, d in zip(solar_kW, demand_kW)],
                 color='#FFDDBB', alpha=1, interpolate=True,
                 label='Extra solar (could be stored)')

# Blue fill - Shortage
plt.fill_between(hour, solar_kW, demand_kW,
                 where=[s < d for s, d in zip(solar_kW, demand_kW)],
                 color='#BDD7EE', alpha=1, interpolate=True,
                 label='Shortage (grid or battery)')


plt.annotate('Biggest demand at 20:00,\nbut no sun',
             xy=(20, 1.55), xytext=(12.5, 1.85),
             fontsize=10,
             arrowprops=dict(arrowstyle='->', color='black', lw=1.2))

plt.title("Solar production vs family demand (30-day average)", fontweight='bold', fontsize=12)
plt.xlabel("Hour of day")
plt.ylabel("Power (kW)")
plt.xlim(0, 23)
plt.ylim(0, 2.2)
plt.xticks(range(0, 24, 2))
plt.yticks([0, 0.5, 1.0, 1.5, 2.0])
plt.grid(True, color='#DDDDDD', linewidth=0.8)
plt.legend(loc='upper left', frameon=True)
plt.tight_layout()
plt.savefig("graph1.png", dpi=200, bbox_inches="tight")
plt.show()



