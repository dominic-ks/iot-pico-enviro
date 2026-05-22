import json
from pimoroni_i2c import PimoroniI2C
from breakout_bme68x import BreakoutBME68X, STATUS_HEATER_STABLE

PINS_BME680 = {"sda": 18, "scl": 19}

# Initialize the I2C and BME680 sensor
bme680 = None
try:
    i2c = PimoroniI2C(**PINS_BME680)
    bme680 = BreakoutBME68X(i2c, address=0x76)
except Exception as e:
    print(json.dumps({"status": "init_warning", "sensor": "bme680", "data": str(e)}) + "\n")

def read_bme680():
    """Read BME680 temperature, pressure, humidity and gas resistance values"""
    if bme680 is None:
        raise RuntimeError("BME680 sensor not available - check power and connection")

    temperature, pressure, humidity, gas_resistance, status, _, _ = bme680.read()
    gas_valid = bool(status & STATUS_HEATER_STABLE)

    return {
        "temperature": temperature,
        "pressure": pressure,
        "humidity": humidity,
        "gas_resistance": gas_resistance,
        "gas_valid": gas_valid,
    }
