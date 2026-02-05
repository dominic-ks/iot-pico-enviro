import dht
import machine

# Initialize DHT22 sensor on GP6 with pull-up
dht_sensor = dht.DHT22(machine.Pin(6, machine.Pin.IN, machine.Pin.PULL_UP))

def read_dht22():
    """Read DHT22 temperature and humidity sensor values and return as a dictionary"""
    try:
        dht_sensor.measure()
        temperature = dht_sensor.temperature()
        humidity = dht_sensor.humidity()
        return {
            "temperature": temperature,
            "humidity": humidity
        }
    except Exception as e:
        raise e