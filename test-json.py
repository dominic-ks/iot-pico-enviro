import ujson

# Simulated PMS5003 output as a string (in reality, this would come from the sensor)
sensor_output = """
PM1.0 ug/m3 (ultrafine particles):                             56
PM2.5 ug/m3 (combustion particles, organic compounds, metals): 61
PM10 ug/m3  (dust, pollen, mould spores):                      61
PM1.0 ug/m3 (atmos env):                                       37
PM2.5 ug/m3 (atmos env):                                       46
PM10 ug/m3 (atmos env):                                        55
>0.3um in 0.1L air:                                            0
>0.5um in 0.1L air:                                            0
>1.0um in 0.1L air:                                            0
>2.5um in 0.1L air:                                            0
>5.0um in 0.1L air:                                            0
>10um in 0.1L air:                                             0
"""

def parse_sensor_output(output):
    data = {}
    lines = output.strip().split('\n')
    for line in lines:
        # Split the line into key and value
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            
            # Clean up the key for JSON compatibility
            json_key = key.replace(' ', '_').replace('(', '').replace(')', '').replace('>', '').strip('_')
            
            # Convert the value to an integer
            try:
                data[json_key] = int(value)
            except ValueError:
                data[json_key] = value
    
    return data

# Parse the output
parsed_data = parse_sensor_output(sensor_output)

# Convert to JSON
json_data = ujson.dumps(parsed_data)
print(json_data)
