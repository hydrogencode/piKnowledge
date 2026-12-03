title: Calibrate a compass module away from interference
keywords: compass modulu kalibrasyon, manyetik parazit, pusula sensoru dogruluk
1. Move the compass module away from large metal objects and running motors before calibrating.
2. Follow the library's calibration routine, usually rotating the sensor through a full circle.
3. Store the calibration offsets so they can be reapplied without recalibrating every boot.
4. Recalibrate if the sensor is permanently relocated near a different source of magnetic interference.
Pitfalls: calibrating a compass module too close to the Pi's own power circuitry can bake in an inaccurate offset that looks consistent but is still wrong.
