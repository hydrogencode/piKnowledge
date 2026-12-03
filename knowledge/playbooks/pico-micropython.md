title: Raspberry Pi Pico with MicroPython
keywords: pico, rp2040, micropython, thonny, pico w, mikrodenetleyici
1. Flash MicroPython: hold BOOTSEL, plug in, copy the official UF2 file to the RPI-RP2 drive.
2. Use Thonny (select MicroPython Raspberry Pi Pico) or mpremote (pip in a venv) to run code.
3. Save the program as main.py on the Pico to run at power-up.
4. Use mpremote connect /dev/ttyACM0 run file.py for quick tests.
Pitfalls: copying the wrong UF2 for Pico W; port busy in another program.
