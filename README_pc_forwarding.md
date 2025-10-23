PC -> EV3 forwarding (PS3 controller) guide

Goal
----
Use your Windows laptop with the PS3 controller to send motor commands to an EV3 running Pybricks MicroPython (no SD card needed).

Overview
--------
- The Windows sender (`windows_ps3_sender.py`) reads the PS3 controller using `pygame` and forwards motor commands over a serial COM port (Bluetooth SPP or USB serial).
- The EV3 receiver (`ev3_receiver_main.py`) runs on the EV3 (Pybricks) as `main.py` and reads lines from its standard input (connected when the PC opens a serial/COM connection to the brick). It then drives motors B and C.

Windows setup
-------------
1. Install Python 3.10+ and pip if you don't have them.
2. Install packages:

```powershell
pip install pygame pyserial
```

3. Pair the PS3 controller to Windows:
   - With a PS3 controller, connect it via USB first to the PC; Windows will usually detect it. Some PS3 controllers require third-party tools to fully support; if USB doesn't work, use SCPToolkit or DS4Windows (note: these tools can be finicky).
   - Alternatively, you can pair the controller over Bluetooth if your PC supports it.

4. Pair EV3 and Windows over Bluetooth SPP (optional but recommended):
   - On the EV3, enable Bluetooth and set it visible (use EV3 menu -> Bluetooth -> Visibility -> On).
   - On Windows, add a Bluetooth device and select the EV3 when discovered.
   - In Windows Bluetooth settings -> More Bluetooth options -> COM ports, add an outgoing COM port to the EV3 (this creates something like COM5). Note the COM port number.

5. Run the Windows sender:

```powershell
# test mode (no serial)
python windows_ps3_sender.py --test

# actual mode, replace COM5 with your COM port
python windows_ps3_sender.py COM5 --baud 115200
```

EV3 setup (Pybricks)
--------------------
1. Copy `ev3_receiver_main.py` to the EV3 and name it `main.py` so it runs under Pybricks MicroPython. Use the EV3 extension or file transfer tool you usually use.
2. Run the program on the EV3. It will wait for input from the serial/stdin and beep once started.

Testing
-------
- Start `main.py` on the EV3.
- Start `windows_ps3_sender.py` on the PC targeting the COM port connected to the EV3.
- Move the right stick—lines like `L:30;R:50` should be sent to the EV3 and motors should respond.

Troubleshooting
---------------
- If the EV3 doesn't receive serial data: Windows may not have created an outgoing COM port to the EV3. Revisit Bluetooth settings and ensure an SPP/serial profile was added.
- If PS3 controller isn't recognized by Windows: try connecting with USB; some PS3 controllers need SCPToolkit or DS4Windows to be better supported.
- If motors jitter: reduce the send rate in the sender (lower from 30Hz to 10Hz) or add smoothing on the EV3 side.

Alternative: USB cable tethering
--------------------------------
If Bluetooth pairing is unreliable, you can try connecting the EV3 to the PC using the EV3 USB cable. Some EV3 Windows drivers expose a serial port over USB; check Device Manager when you connect the EV3. If a COM port shows, use that COM port with the sender script.

If you want, I can:
- Add a Windows test utility that prints joystick axes (already included: run with --test) or log to file.
- Help you step-by-step with Windows Bluetooth pairing (I can give exact PowerShell / Control Panel navigation and what to click).

Which of the following should I do next?
- Walk you through pairing EV3 ↔ Windows over Bluetooth step-by-step (I can give exact clicks/PowerShell)
- Add smoothing/filtering to the EV3 receiver to avoid jitter
- Add a logging mode to the sender so you can see axis values in a GUI window

Tell me which and I'll proceed.