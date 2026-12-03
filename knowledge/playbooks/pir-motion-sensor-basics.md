title: Detect movement with a PIR motion sensor
keywords: pir sensor kullanimi, hareket algilama, kizilotesi degisim sensoru
1. Wire the PIR sensor's output pin to a GPIO input, following its specific voltage requirements.
2. Allow the sensor a warm-up period after power-on before trusting its readings.
3. Adjust the sensitivity and delay settings on the sensor module if it has physical trim pots.
4. Expect occasional false triggers from warm moving objects other than people, like pets or sunlight shifts.
Pitfalls: placing a PIR sensor facing a window can cause false triggers from sunlight changes or outdoor movement.
