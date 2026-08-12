import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# ---- Helpers ---- #
def voltage_to_adc(voltage: float, v_ref: float = 5.0) -> int:
    if voltage <= 0.0:
        return 0
    if voltage >= v_ref:
        return 1023
    return round((voltage * 1023.0) / v_ref)

# ---- Data (Cleaned & Paired) ---- #
voltage_curve_temps = [40, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95] 
voltage_curve_voltages = [
    3.87, 3.998, 4.15, 4.25, 4.31,
    4.4,  4.47, 4.624, 4.67, 4.712,
    4.736
]

voltage_curve_values = [voltage_to_adc(volt) for volt in voltage_curve_voltages]

# Sort data monotonically by temperature
x_data = np.array(voltage_curve_temps)
y_adc = np.array(voltage_curve_values)
y_volt = np.array(voltage_curve_voltages)

sort_idx = np.argsort(x_data)
x_sorted = x_data[sort_idx]
y_adc_sorted = y_adc[sort_idx]
y_volt_sorted = y_volt[sort_idx]

# Dense grid for evaluation
x_dense = np.linspace(x_sorted.min(), x_sorted.max(), 300)

# ==========================================
# FIGURE 1: ADC Values (Raw vs Interpolated)
# ==========================================
adc_spline = CubicSpline(x_sorted, y_adc_sorted)
y_adc_smooth = adc_spline(x_dense)

plt.figure(figsize=(8, 5))

# Raw connected curve & data points
plt.plot(x_sorted, y_adc_sorted, "--o", color="darkgreen", alpha=0.5, label="Raw Discrete Line")
plt.scatter(x_sorted, y_adc_sorted, color="black", zorder=4, label="Raw ADC Points")

# Interpolated smooth curve
plt.plot(x_dense, y_adc_smooth, color="mediumseagreen", linewidth=2, label="Cubic Spline Fit")

plt.xlabel("Temperature (°C)")
plt.ylabel("ADC Value (10-bit)")
plt.title("ADC vs Temperature: Raw vs Cubic Spline Interpolation")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("ADC_results_combined.png", dpi=300)
plt.close()

# ==========================================
# FIGURE 2: Voltage (Raw vs Interpolated)
# ==========================================
volt_spline = CubicSpline(x_sorted, y_volt_sorted)
y_volt_smooth = volt_spline(x_dense)

plt.figure(figsize=(8, 5))

# Raw connected voltage curve & data points
plt.plot(x_sorted, y_volt_sorted, "--o", color="darkred", alpha=0.5, label="Raw Voltage Line")
plt.scatter(x_sorted, y_volt_sorted, color="black", zorder=4, label="Raw Voltage Points")

# Interpolated smooth voltage curve
plt.plot(x_dense, y_volt_smooth, color="crimson", linewidth=2, label="Cubic Spline Voltage Fit")

plt.xlabel("Temperature (°C)")
plt.ylabel("Voltage (V)")
plt.title("Voltage vs Temperature: Raw vs Cubic Spline Interpolation")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("Voltage_results_smooth.png", dpi=300)
plt.close()

print("Figures successfully saved: 'ADC_results_combined.png' and 'Voltage_results_smooth.png'")