#!/usr/bin/env pybricks-micropython
#  terminal shortcut

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.parameters import Port
from pybricks.tools import wait
import sys

ev3 = EV3Brick()
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)

# helper to set motor speed in percent (dc)
def set_speeds(l, r):
    # l,r in -100..100
    left_motor.dc(l)
    right_motor.dc(r)


def parse_line(line):
    try:
        parts = line.strip().split(';')
        l = 0
        r = 0
        for p in parts:
            if not p:
                continue
            k, v = p.split(':')
            if k == 'L':
                l = int(v)
            elif k == 'R':
                r = int(v)
        return l, r
    except Exception:
        return None


ev3.speaker.beep()
print('Receiver started; waiting for commands')
# Read from standard input continuously
while True:
    try:
        line = sys.stdin.readline()
        if not line:
            wait(50)
            continue
        parsed = parse_line(line)
        if parsed:
            l, r = parsed
            set_speeds(l, r)
        else:
            t = line.strip()
            if t == 'TEST:OK':
                # two beeps = success
                ev3.speaker.beep()
                ev3.speaker.beep()
            elif t == 'TEST:FAIL':
                # one beep = fail  
                ev3.speaker.beep()
                #  hey at least wwe check if it beeps or not, at least i runs something :)
    except Exception as e:
        print('Error reading line:', e)
        wait(100)
#  ay the goat :) 67
