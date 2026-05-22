import sys
import time
import json
import select
from pms5003 import PMS5003
import machine
from adc import read_mq135
from mics6814 import read_mics6814
from dht22 import read_dht22
from bme680 import read_bme680

# Initialize the LED
led = machine.Pin("LED", machine.Pin.OUT)
led.on()

# Initialize the PMS5003 sensor
pms5003 = None
try:
    pms5003 = PMS5003(
        uart=machine.UART(1, tx=machine.Pin(4), rx=machine.Pin(5), baudrate=9600),
        pin_enable=machine.Pin(3),
        pin_reset=machine.Pin(2),
        mode="active"
    )
except Exception as e:
    print(json.dumps({"status": "init_warning", "sensor": "pms5003", "data": str(e)}) + "\n")

def process_command(command, request_meta=None):
    if command == 'read-pms5003':
        try:
            if pms5003 is None:
                raise RuntimeError("PMS5003 sensor not available - check power and connection")
            data = pms5003.read()
            response_data = [
                {"slug": "pm1_0_standard", "name": "PM1.0 (standard)", "value": data.pm_ug_per_m3(1.0)},
                {"slug": "pm2_5_standard", "name": "PM2.5 (standard)", "value": data.pm_ug_per_m3(2.5)},
                {"slug": "pm10_standard", "name": "PM10 (standard)", "value": data.pm_ug_per_m3(10)},
                {"slug": "pm1_0_atmos", "name": "PM1.0 (atmospheric)", "value": data.pm_ug_per_m3(1.0, atmospheric_environment=True)},
                {"slug": "pm2_5_atmos", "name": "PM2.5 (atmospheric)", "value": data.pm_ug_per_m3(2.5, atmospheric_environment=True)},
                {"slug": "pm10_atmos", "name": "PM10 (atmospheric)", "value": data.pm_ug_per_m3(10, atmospheric_environment=True)},
                {"slug": "particles_0_3um", "name": ">0.3um in 0.1L air", "value": data.pm_per_1l_air(0.3)},
                {"slug": "particles_0_5um", "name": ">0.5um in 0.1L air", "value": data.pm_per_1l_air(0.5)},
                {"slug": "particles_1_0um", "name": ">1.0um in 0.1L air", "value": data.pm_per_1l_air(1.0)},
                {"slug": "particles_2_5um", "name": ">2.5um in 0.1L air", "value": data.pm_per_1l_air(2.5)},
                {"slug": "particles_5_0um", "name": ">5.0um in 0.1L air", "value": data.pm_per_1l_air(5.0)},
                {"slug": "particles_10um", "name": ">10um in 0.1L air", "value": data.pm_per_1l_air(10)},
            ]
            response = {"receivedCommand": command, "status": "success", "data": response_data}
        except Exception as e:
            response = {"receivedCommand": command, "status": "fail", "data": str(e)}
    elif command == 'read-mq135':
        try:
            mq135_data = read_mq135()
            response_data = [
                {"slug": "adc", "name": "ADC Reading", "value": mq135_data["adc"]},
                {"slug": "adcmax", "name": "ADC Max", "value": mq135_data["adcmax"]},
                {"slug": "rsro", "name": "RS/RO Ratio", "value": mq135_data["rsro"]},
                {"slug": "lnrsroa", "name": "ln(RS/RO/A)", "value": mq135_data["lnrsroa"]},
                {"slug": "ppm", "name": "CO2 PPM", "value": mq135_data["ppm"]},
            ]
            response = {"receivedCommand": command, "status": "success", "data": response_data}
        except Exception as e:
            response = {"receivedCommand": command, "status": "fail", "data": str(e)}
    elif command == 'read-mics6814':
        try:
            mics6814_data = read_mics6814()
            response_data = [
                {"slug": "oxidising", "name": "Oxidising", "value": mics6814_data["oxidising"]},
                {"slug": "reducing", "name": "Reducing", "value": mics6814_data["reducing"]},
                {"slug": "nh3", "name": "NH3", "value": mics6814_data["nh3"]},
            ]
            response = {"receivedCommand": command, "status": "success", "data": response_data}
        except Exception as e:
            response = {"receivedCommand": command, "status": "fail", "data": str(e)}
    elif command == 'read-dht22':
        try:
            dht22_data = read_dht22()
            response_data = [
                {"slug": "temperature", "name": "Temperature (°C)", "value": dht22_data["temperature"]},
                {"slug": "humidity", "name": "Humidity (%)", "value": dht22_data["humidity"]},
            ]
            response = {"receivedCommand": command, "status": "success", "data": response_data}
        except Exception as e:
            response = {"receivedCommand": command, "status": "fail", "data": str(e)}
    elif command == 'read-bme680':
        try:
            bme680_data = read_bme680()
            response_data = [
                {"slug": "temperature", "name": "Temperature (°C)", "value": bme680_data["temperature"]},
                {"slug": "pressure", "name": "Pressure (hPa)", "value": bme680_data["pressure"]},
                {"slug": "humidity", "name": "Humidity (%)", "value": bme680_data["humidity"]},
                {"slug": "gas_resistance", "name": "Gas Resistance (Ω)", "value": bme680_data["gas_resistance"]},
                {"slug": "gas_valid", "name": "Gas Reading Valid", "value": bme680_data["gas_valid"]},
            ]
            response = {"receivedCommand": command, "status": "success", "data": response_data}
        except Exception as e:
            response = {"receivedCommand": command, "status": "fail", "data": str(e)}
    else:
        response = {"receivedCommand": command, "status": "fail", "data": "Unknown command"}

    # Include requestMeta if provided
    if request_meta is not None:
        response["requestMeta"] = request_meta

    return response

def read_input():
    # Read non-blocking input with select
    if select.select([sys.stdin], [], [], 0)[0]:
        line = sys.stdin.readline().strip()
        if not line:
            return None
        return line
    return None

def write_output(response):
    # Ensure response is a single line JSON and properly terminated
    print(response + "\n")

def main():
    while True:
        input_line = read_input()
        if input_line:
            try:
                # Expecting the entire input line to be a JSON object
                command_json = json.loads(input_line)
                command = command_json.get("command")
                request_meta = command_json.get("requestMeta")  # Extract requestMeta
                print(command)
                if command:
                    response = process_command(command, request_meta)  # Pass requestMeta
                else:
                    response = {"status": "fail", "data": "Invalid command format"}
            except json.JSONDecodeError as e:
                response = {"status": "fail", "data": "Invalid JSON format: " + str(e)}
            
            response_json = json.dumps(response)
            write_output(response_json)
            
            # Small delay to avoid reading back echoed data
            time.sleep(0.1)
        
        # Small delay in the main loop to avoid busy-waiting
        time.sleep(0.1)

if __name__ == "__main__":
    main()
