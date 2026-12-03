title: Avoid exceeding the Pi's combined USB power budget
keywords: usb cihaz guc butcesi, birden fazla cihaz baglama, toplam akim sinirlama
1. Check the current draw of each USB peripheral connected to the Pi at the same time.
2. Add up their combined draw and compare it against what the Pi's power supply and ports can provide.
3. Use a powered USB hub to offload current-hungry devices instead of drawing everything through the Pi.
4. Watch for symptoms like random disconnects or reboots under combined peripheral load.
Pitfalls: each device working fine alone doesn't guarantee they'll all work together, since the combined draw is what actually matters.
