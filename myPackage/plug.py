# plug.py
import RPi.GPIO as GPIO
import time


class plug:
    # Controls the GPIO relay for the lamp
    # onOff: Boolean, True = ON, False = OFF
    def switch(self, onOff):
        GPIO.setwarnings(False)
        Relay_Ch3 = 21  # GPIO pin for relay channel
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(Relay_Ch3, GPIO.OUT)
        GPIO.output(Relay_Ch3, GPIO.LOW if onOff else GPIO.HIGH)
        time.sleep(1)  # Allow time for relay to settle

    # Test the light on startup
    def bootUpLights(self):
        time.sleep(0.5)
        self.switch(True)
        time.sleep(0.5)
        self.switch(False)
