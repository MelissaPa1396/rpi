from machine import Pin
from utime import sleep

pin0 = Pin(0,Pin.OUT)

print("LED blika")
while True:
    try: 
        pin0.toggle()
        sleep(1)
    except KeyboardInterrupt:
        print("Konec")
        break
