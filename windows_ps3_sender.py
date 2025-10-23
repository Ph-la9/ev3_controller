"""
Windows PS3 -> EV3 forwarder

Reads a PS3 controller on Windows using pygame and forwards compact motor commands
over a serial COM port (Bluetooth SPP or USB serial).

Usage:
  python windows_ps3_sender.py COM3

Install requirements:
  pip install pygame pyserial

Controls mapping (default):
  Right stick (axes 2, 3) -> forward/turn mapped to left/right motor speeds

Sends lines like: L:<left_speed>;R:<right_speed>\n
Where speeds are integers -100..100

Run in test mode without a COM port to print commands to the console:
  python windows_ps3_sender.py --test

  credit ai, i dont want to write these comments myself :(     67

"""

import sys
import time
import argparse

try:
    import pygame
except Exception as e:
    print('pygame not found. Install with: pip install pygame')
    raise

try:
    import serial
except Exception:
    serial = None


def scale(val, src_min, src_max, dst_min=-100, dst_max=100):
   
    if src_max == src_min:
        return 0
    ratio = float(val - src_min) / float(src_max - src_min)
    return int(dst_min + ratio * (dst_max - dst_min))


def find_ps3_joystick():
    pygame.joystick.init()
    for i in range(pygame.joystick.get_count()):
        j = pygame.joystick.Joystick(i)
        j.init()
        name = j.get_name().lower()
        if 'playstation' in name or 'ps3' in name or 'sony' in name or 'wireless' in name:
            return j
    # fallback: return first joystick
    if pygame.joystick.get_count() > 0:
        j = pygame.joystick.Joystick(0)
        j.init()
        return j
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('port', nargs='?', help='Serial port (COMx) to send to')
    parser.add_argument('--baud', type=int, default=115200, help='Serial baud rate')
    parser.add_argument('--test', action='store_true', help='Run without serial (print only)')
    args = parser.parse_args()

    pygame.init()

    joystick = find_ps3_joystick()
    if not joystick:
        print('No joystick found. Connect PS3 controller (USB preferred) and try again.')

    print('Using joystick:', joystick.get_name())
    print('Axes:', joystick.get_numaxes())
    print('Buttons:', joystick.get_numbuttons())

    ser = None
    if not args.test:
        if not args.port:
            print('No COM port provided. Use --test to run without serial.')
            sys.exit(1)
        if serial is None:
            print('pyserial not installed. Install with: pip install pyserial')
            sys.exit(1)
        try:
            ser = serial.Serial(args.port, args.baud, timeout=0.1)
            print(f'Opened serial port {args.port} at {args.baud}')
            time.sleep(1.0)
        except Exception as e:
            print('Failed to open serial port:', e)
            sys.exit(1)

    # Send a startup test message so the EV3 can beep once (fail) or twice (ok)  so we can trace the error
    try:
        if ser:
            if joystick:
                ser.write(b'TEST:OK\n')
            else:
                ser.write(b'TEST:FAIL\n')
    except Exception as e:
        print('Failed to send startup test message:', e)

    # mapping: PS3 uses axes: 0=Lx,1=Ly,2=Rx,3=Ry 
    # detect axes count and choose the right pair; default to axes 2,3 if available

    axis_rx = 2
    axis_ry = 3
    if joystick.get_numaxes() < 4:
        axis_rx = 0
        axis_ry = 1

    try:
        clock = pygame.time.Clock()
        while True:
            pygame.event.pump()
            rx = joystick.get_axis(axis_rx)
            ry = joystick.get_axis(axis_ry)
            # rx,ry are floats in -1.0..1.0 (center 0.0)
            # convert to 0..255 style then map like original script
        
            forward = int(-ry * 100)  
            turn = int(rx * 100)

            left_speed = max(-100, min(100, forward - turn))
            right_speed = max(-100, min(100, forward + turn))

            line = f'L:{left_speed};R:{right_speed}\n'
            if ser:
                try:
                    ser.write(line.encode('ascii'))
                except Exception as e:
                    print('Serial write failed:', e)
                    ser.close()
                    ser = None
                    # fall back to printing
                    print(line.strip())
            else:
                print(line.strip())

            clock.tick(30)
    except KeyboardInterrupt:
        print('Exiting')
    finally:
        if ser and ser.is_open:
            ser.close()


if __name__ == '__main__':
    main()
