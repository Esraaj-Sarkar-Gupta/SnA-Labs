# Esraaj Sarkar Gutpa
# 11th Aug, 2026

import matplotlib.pyplot as plt
import numpy as np

heating_curve_temps : list = [
    27, 44, 55, 60, 63, 70, 80, 87, 90, 95, 100
]

heating_curve_resistances : list = [
    6.38, 3.22, 2.05, 1.95, 1.763, 1.350, 1.055,
    0.829, 0.715, 0.585, 0.570
]

cooling_curve_temps : list = [
    95, 90, 85, 83, 77, 65, 60, 57,
    55,
]

cooling_curve_resistances : list = [
    0.720, 0.65, 0.808, 1.000, 1.6, 1.828, 1.93,
    2.48, 3.527
]

plt.figure()
plt.plot(
    heating_curve_temps,
    heating_curve_resistances,
    color = "red", 
    label = "Heating Curve",
)

plt.plot(
    cooling_curve_temps,
    cooling_curve_resistances,
    color = "blue",
    label = "Cooling Curve",
)

plt.xlabel("Temperature (C)")
plt.ylabel("Resistance (kilo Ohms)")
plt.legend()
plt.grid()

plt.savefig("thermister_curve.png")
