title: Plant watering with a soil moisture sensor
keywords: toprak nemi, soil moisture, bitki sulama, plant watering, sulama, pompa, pump
1. Capacitive sensors last longer than resistive ones; they give analog values, so use an ADC (MCP3008 or ADS1115).
2. Calibrate dry (air) and wet (water) readings and map to a percentage.
3. Run a small pump through a relay or MOSFET with its own supply; water in short bursts and wait.
4. Add a maximum run time so a sensor failure cannot flood the plant.
Pitfalls: resistive probes corrode; pump running forever on a bad reading.
