import time
from machine import Pin
class SimpleTimer:
    def __init__(self, pin=25):
        self.led = Pin(pin, Pin.OUT)
        self.led.off()  # Start with LED off
    def run_timer(self, seconds=10):
        print(f" Timer started for {seconds} seconds")
        print(" LED is ON")
        # Turn LED on
        self.led.on()
        # Wait for the specified time
        time.sleep(seconds)
        
        # Turn LED off when timer completes
        self.led.off()
        print(" Timer completed! LED is OFF")

# Usage
timer = SimpleTimer()
timer.run_timer(15)  # 15-second timer

