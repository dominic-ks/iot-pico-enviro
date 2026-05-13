import json
from pimoroni_i2c import PimoroniI2C
from breakout_mics6814 import BreakoutMICS6814

PINS_BREAKOUT_GARDEN = {"sda": 16, "scl": 17}
PINS_PICO_EXPLORER = {"sda": 20, "scl": 21}

# Initialize the I2C and gas sensor
gas = None
try:
    i2c = PimoroniI2C(**PINS_BREAKOUT_GARDEN)
    gas = BreakoutMICS6814(i2c)
    gas.set_brightness(1.0)
except RuntimeError as e:
    print(json.dumps({"status": "init_warning", "sensor": "mics6814", "data": str(e)}) + "\n")

def read_mics6814():
    """Read MICS6814 gas sensor values and return as a dictionary"""
    if gas is None:
        raise RuntimeError("MICS6814 sensor not available - check power and connection")
    
    oxidising = gas.read_oxidising()
    reducing = gas.read_reducing()
    nh3 = gas.read_nh3()
    
    return {
        "oxidising": oxidising,
        "reducing": reducing,
        "nh3": nh3
    }