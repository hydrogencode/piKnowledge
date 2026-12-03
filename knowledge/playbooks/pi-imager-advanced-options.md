title: Preconfigure wifi and SSH with Raspberry Pi Imager
keywords: raspberry pi imager, gelismis secenekler, imager ile wifi ssh ayari, ilk kurulum onceden ayarlama
1. Open Raspberry Pi Imager and choose the OS image to write.
2. Open the advanced options, often through a gear icon, before writing the image.
3. Set the hostname, enable SSH, and enter wifi credentials in the advanced settings.
4. Write the image, then boot the Pi, which should come up already connected and reachable over SSH.
Pitfalls: a wifi password entered incorrectly in advanced options fails silently until you notice the Pi never appears on the network.
