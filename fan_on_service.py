#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

led = LED(4) # Escoger gpio number

led.on()  # Enciende el LED

while(1):
	sleep(60)  # Espera 5 segundos

#led.off() # Apaga el LED