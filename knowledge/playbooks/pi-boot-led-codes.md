title: Diagnose a Pi that won't boot using the status LED
keywords: pi acilmiyor led, boot led kodu, yesil led yanip sonuyor, power led hatasi
1. Count the pattern of the status LED flashes during a failed boot attempt.
2. Match the flash count to the documented error, such as a missing firmware file or bad SD card.
3. Reflash the SD card with a fresh OS image if the pattern points to corrupted boot files.
4. Try a different power supply if the pattern points to undervoltage instead.
Pitfalls: a dim or flickering normal LED can also just mean a marginal power supply rather than a hardware fault.
