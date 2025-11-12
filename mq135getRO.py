import machine
import utime

analog_value = machine.ADC(27)
MAX = 65536

measurements = []
for _ in range(100):  # Take 100 readings
    adc = analog_value.read_u16()
    adcmax = MAX - adc
    rs = adcmax  # Assuming RL (Load Resistance) is integrated into your sensor module
    measurements.append(rs)
    utime.sleep(0.2)  # Wait between readings

RO = sum(measurements) / len(measurements)  # Average value
print(f"Calibrated RO: {RO}")
