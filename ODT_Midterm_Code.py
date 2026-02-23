from machine import Pin
from neopixel import NeoPixel
import time

# STEPPER MOTOR
in1 = Pin(4, Pin.OUT)
in2 = Pin(27, Pin.OUT)
in3 = Pin(14, Pin.OUT)
in4 = Pin(26, Pin.OUT)

# EARPHONE PIN
music = Pin(5, Pin.OUT)

# NEOPIXEL 
np = NeoPixel(Pin(15, Pin.OUT), 16)

baseDuration = 1134
#notes for fur elise
REST = 0
E5  = 659
DS5 = 622
B4  = 494
D5  = 587
C5  = 523
A4  = 440
C4  = 262
E4  = 330
GS4 = 415
F4  = 349
F5  = 698
G4  = 392

#the melody together
FUR_ELISE = [
    (E5,200),(DS5,200),(E5,200),(DS5,200),(E5,200),(B4,200),(D5,200),(C5,200),
    (A4,400),(REST,200),
    (C4,200),(E4,200),(A4,200),
    (B4,400),(REST,200),
    (E4,200),(GS4,200),(B4,200),
    (C5,400),(REST,200),
    (E4,200),(E5,200),(DS5,200),
    (E5,200),(DS5,200),(E5,200),(B4,200),(D5,200),(C5,200),
    (A4,400),(REST,200),
    (C4,200),(E4,200),(A4,200),
    (B4,400),(REST,200),
    (E4,200),(C5,200),(B4,200),
    (A4,600),(REST,200),
    (B4,200),(C5,200),(D5,200),
    (E5,600),
    (G4,200),(F5,200),(E5,200),
    (D5,600),
    (F4,200),(E5,200),(D5,200),
    (C5,600),
    (E4,200),(D5,200),(C5,200),
    (B4,400),(REST,200),
    (E5,200),(DS5,200),(E5,200),(DS5,200),(E5,200),(B4,200),(D5,200),(C5,200),
    (A4,400),(REST,200),
    (C4,200),(E4,200),(A4,200),
    (B4,400),(REST,200),
    (E4,200),(GS4,200),(B4,200),
    (C5,400),(REST,200),
    (E4,200),(E5,200),(DS5,200),
    (E5,200),(DS5,200),(E5,200),(B4,200),(D5,200),(C5,200),
    (A4,400),(REST,200),
    (C4,200),(E4,200),(A4,200),
    (B4,400),(REST,200),
    (E4,200),(C5,200),(B4,200),
    (A4,600),
]

#converting Hz to time durations(how much time one note will play for)
def play_note(freq, duration_ms):
    if freq == REST:
        music.off()
        time.sleep_ms(duration_ms)
        return
    change = (500000 // freq) - baseDuration
    cycles = (freq * duration_ms) // 1000
    for _ in range(cycles):
        music.on()
        time.sleep_us(baseDuration + change)
        music.off()
        time.sleep_us(baseDuration + change)

delay = 0.004

while(1):
    # light up all neopixels purple
    for i in range(16):
        np[i] = (70, 0, 70)
    np.write()

    # spin stepper motor one cycle
    in1.on(); in2.off(); in3.off(); in4.off()
    time.sleep(delay)
    in1.off(); in2.on(); in3.off(); in4.off()
    time.sleep(delay)
    in1.off(); in2.off(); in3.on(); in4.off()
    time.sleep(delay)
    in1.off(); in2.off(); in3.off(); in4.on()
    time.sleep(delay)

    # play full song
    for freq, duration in FUR_ELISE:
        play_note(freq, duration)
    time.sleep(1)
