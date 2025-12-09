import machine
import utime
import math

RO = 109776.374069378
A = 1.653125
T = -0.00362905493689368
MAX = 65536

analog_value = machine.ADC(27)
digital_pin = machine.Pin(26, machine.Pin.IN)
led = machine.Pin("LED", machine.Pin.OUT)

def read_mq135():
    adc = analog_value.read_u16()
    adcmax = MAX - adc
    rsro = adcmax / RO
    rsroa = rsro / A
    lnrsroa = math.log(rsroa)
    ppm = lnrsroa / T
    # LED logic (optional)
    if ppm > 425:
        led.on()
    else:
        led.off()
    return {
        "adc": adc,
        "adcmax": adcmax,
        "rsro": rsro,
        "lnrsroa": lnrsroa,
        "ppm": ppm
    }

# Example usage: get one reading if run as main
if __name__ == "__main__":
    result = read_mq135()
    print(result)