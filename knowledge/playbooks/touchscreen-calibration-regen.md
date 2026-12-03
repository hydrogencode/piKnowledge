title: Fix a touchscreen after a resolution change
keywords: touchscreen kalibrasyon, dokunmatik ekran yanlis nokta, cozunurluk degisince dokunmatik sorunu
1. Check whether the touchscreen driver stores a calibration file tied to a specific resolution or orientation.
2. Regenerate or delete that calibration file after changing display settings.
3. Run the calibration utility again if the touchscreen offers one.
4. Reboot after recalibrating to make sure the new settings load cleanly.
Pitfalls: an old calibration file left in place after a resolution change can make touch points land in the wrong spot entirely.
