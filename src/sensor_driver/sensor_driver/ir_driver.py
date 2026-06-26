import RPi.GPIO as GPIO
from .pins import IR_PIN

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

GPIO.setup(IR_PIN, GPIO.IN)


def obstacle_detected():
    return GPIO.input(IR_PIN) == 0
