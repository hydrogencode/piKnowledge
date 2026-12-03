title: GPS module
keywords: gps, konum, location, neo-6m, gpsd, coordinates, koordinat
1. Connect the module to UART (serial0) or USB; enable the serial hardware and disable the serial console.
2. Install gpsd and gpsd-clients; check with cgps -s.
3. A first fix needs open sky and several minutes.
4. Read positions in Python with the gps library or by parsing NMEA lines.
Pitfalls: testing indoors; serial console still on the UART.
