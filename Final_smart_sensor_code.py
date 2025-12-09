from picozero import DistanceSensor, LED, Buzzer, Servo
from time import sleep

# LEDs 
led_right = LED(16)
led_left = LED(17)

# Buzzer
buzzer = Buzzer(13)

# Servos (Not fully 0-180 degrees because they kept hitting eachother)
MIN_PULSE = 750 / 1_000_000
MAX_PULSE = 2300 / 1_000_000

servo_right = Servo(pin=18, min_pulse_width=MIN_PULSE, max_pulse_width=MAX_PULSE)
servo_left = Servo(pin=21, min_pulse_width=MIN_PULSE, max_pulse_width=MAX_PULSE)

# Distance sensors
ds_right = DistanceSensor(echo=5, trigger=4)
ds_left = DistanceSensor(echo=1, trigger=0)

"""
This function alerts when something is to close by setting how bright the led is and also how fast the buzzer plays
    inputs: led(str): Which led to change the brightness off 
            brightness(int): How bright or dim to set the led too 
            time_interval(int): How fast or slow to turn the buzzer on
    outputs: None
"""
def alert(led, brightness, time_interval):
    led.value = brightness
    buzzer.on()
    sleep(0.05)
    buzzer.off()
    sleep(time_interval)

servo_right.pulse()
servo_left.pulse()

#Code for the right distance sensor and alarm 
while True:
    distance_right = (ds_right.distance or 0) * 100 #Converts units to cm
    print(f"Right: {distance_right:.1f} cm") #This is mostly for testing and isnt really needed 

    if 30 >= distance_right > 20:
        alert(led_right, 0.3, 0.6)
    elif 20 >= distance_right > 10:
        alert(led_right, 0.6, 0.3)
    elif 10 >= distance_right > 0:
        alert(led_right, 1.0, 0.05)
    else:
        led_right.off()

    sleep(0.2)

    #Code for the left distance sensor and alarm 
    distance_left = (ds_left.distance or 0) * 100 # I include or 0 because when testing I got an error where none was returned and it broke my whole code so to fix this if none is returned it just uses the value 0
    print(f"Left: {distance_left:.1f} cm") #This is mostly for testing and isnt really needed 

    if 30 >= distance_left > 20:
        alert(led_left, 0.3, 0.6)
    elif 20 >= distance_left > 10:
        alert(led_left, 0.6, 0.3)
    elif 10 >= distance_left > 0:
        alert(led_left, 1.0, 0.05)
    else:
        led_left.off()

    sleep(0.2)

