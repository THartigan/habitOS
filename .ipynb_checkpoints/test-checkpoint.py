#!/usr/bin/env python3
from sense_hat import SenseHat
from signal import pause

sense = SenseHat()

def on_any(e):
    if e.action == "pressed":
        print(e.direction)

sense.stick.direction_any = on_any
print("Listening. Ctrl+C to exit.")
try:
    pause()
except KeyboardInterrupt:
    pass
