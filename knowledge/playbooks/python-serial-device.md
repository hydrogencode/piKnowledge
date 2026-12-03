title: Talk to serial devices from Python
keywords: seri cihaz, pyserial, serial python, cihazla haberleş, at komut
1. Open with serial.Serial(port, baud, timeout=1); write bytes and read lines.
2. Match baud rate, line endings and flow control to the device's manual.
3. Add the user to dialout; close the port when done.
Pitfalls: port busy in another program.
