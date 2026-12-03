title: Serial communication (UART, USB serial)
keywords: serial, seri port, uart, ttyUSB, ttyACM, arduino serial, pyserial, baud
1. USB serial devices appear as /dev/ttyUSB0 or /dev/ttyACM0; GPIO UART is /dev/serial0 after sudo raspi-config nonint do_serial_hw 0.
2. Add the user to the dialout group.
3. Use pyserial: serial.Serial(port, 9600, timeout=1); both sides must use the same baud rate.
4. Test quickly with minicom or screen PORT 9600.
5. Arduino resets when the port opens; wait about 2 seconds before sending.
Pitfalls: the serial console using the UART; 5 V TX into a Pi RX pin.
