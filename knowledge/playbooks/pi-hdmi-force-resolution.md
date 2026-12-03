title: Force a specific HDMI resolution when auto-detection fails
keywords: pi hdmi cozunurluk zorlama, config txt ekran ayari, otomatik tespit basarisiz
1. Edit config.txt and add hdmi_group and hdmi_mode settings matching the monitor's supported resolution.
2. Set hdmi_force_hotplug if the display isn't detected at all without it.
3. Reboot after each change, since these settings only apply at boot time.
4. Keep SSH access available in case a wrong resolution setting leaves the display blank.
Pitfalls: an unsupported hdmi_mode value for the specific monitor can leave it showing nothing at all until reverted.
