import numpy as np
from scipy.optimize import curve_fit

def func(ppm, A, T):
    return A + T * ppm

ppm_values = np.array([400])  # Replace with your known ppm values
rsro_values = np.log(np.array([30555.61]) / RO)  # Replace with your measured Rs/Ro

popt, pcov = curve_fit(func, ppm_values, rsro_values)
A, T = popt
print(f"Fitted A: {A}, Fitted T: {T}")
