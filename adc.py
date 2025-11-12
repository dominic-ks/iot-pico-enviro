import machine
import utime
import math
 
analog_value = machine.ADC( 27 )
digital_pin = machine.Pin( 26 , machine.Pin.IN )
led = machine.Pin("LED", machine.Pin.OUT)

RO = 109776.374069378
A = 1.653125
T = -0.00362905493689368
MAX = 65536
 
while True:
    # print( 'ADC:' , analog_value.read_u16() , 'PIN:' , digital_pin.value())
    adc = analog_value.read_u16()
    adcmax = MAX - adc
    rsro = adcmax / RO
    rsroa = rsro / A
    lnrsroa = math.log( rsroa )
    ppm = lnrsroa / T
    
    print( 'adc:' , adc , 'adcmax:' , adcmax , 'rsro:' , rsro , 'lnrsroa:' , lnrsroa , 'ppm:' , ppm )
    # print( adc )
    
    if ppm > 425:
        led.on()
    else:
        led.off()
        
    utime.sleep(0.2)