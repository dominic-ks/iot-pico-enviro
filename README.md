# iot-pico-enviro

MicroPython firmware for a Raspberry Pi Pico that exposes a simple JSON-over-serial API for multiple air-quality sensors. Use it to read particulate matter and gas values by sending commands over USB serial and receiving structured JSON responses.

## Supported sensors
- **PMS5003 particulate matter sensor** (UART on pins 4/5 with enable on pin 3 and reset on pin 2) for PM1.0/2.5/10 mass concentrations and particle counts at multiple size bins.
- **MQ135 gas sensor** (analog input on pin 27 with optional digital pin 26 for status LED) for CO₂ estimation along with raw ADC and RS/RO values.
- **Pimoroni MICS6814 breakout** over I²C (SDA 16, SCL 17 by default) for oxidising, reducing, and NH₃ gas measurements. To us
e this sensor, flash the Pico with the relevant Pimoroni MicroPython build described in their getting-started guide: https://le
arn.pimoroni.com/article/getting-started-with-pico.
- **Planned: DHT22 temperature/humidity sensor** will be added next for combined ambient temperature and relative humidity readings.

## Serial JSON API
The firmware listens for newline-terminated JSON objects on standard input and returns a single-line JSON response for each request. Each request must contain a `command` field and can include an optional `requestMeta` object that is echoed back in the response.

### Commands
- `read-pms5003`: Returns particulate matter readings and particle counts.
- `read-mq135`: Returns raw ADC data, derived RS/RO values, and CO₂ ppm estimate.
- `read-mics6814`: Returns oxidising, reducing, and NH₃ gas values.

### Request/response examples
Send a command (newline terminated):
```json
{"command": "read-pms5003", "requestMeta": {"correlationId": "123"}}
```

A successful response:
```json
{"receivedCommand": "read-pms5003", "status": "success", "data": [{"slug": "pm1_0_standard", "name": "PM1.0 (standard)", "value": 8}, {"slug": "pm2_5_standard", "name": "PM2.5 (standard)", "value": 12}], "requestMeta": {"correlationId": "123"}}
```

An invalid command yields:
```json
{"receivedCommand": "unknown", "status": "fail", "data": "Unknown command"}
```

### Notes
- Responses always include `receivedCommand` and `status`. On failure, `data` contains an error message string.
- A small delay is built into the main loop to avoid busy waiting; responses are printed with a trailing newline for easy parsing.

## Running on the Pico
1. Flash MicroPython to the Pico.
2. Copy `main.py`, `adc.py`, `mics6814.py`, and `pms5003.py` to the board.
3. Connect sensors to the pins listed above and open a serial terminal at the MicroPython REPL baud rate.
4. Send JSON commands as shown above; the Pico will stream JSON responses.

## Licensing
The bundled `pms5003.py` driver is MIT licensed as noted in its header. Check individual sensor libraries (e.g., Pimoroni breakout drivers) for their respective licenses. Project-level licensing is not yet specified; add a LICENSE file matching your intended use if distributing.
