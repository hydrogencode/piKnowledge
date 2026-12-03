title: Visual automation with Node-RED
keywords: node-red, nodered, akış, flow, otomasyon, iot dashboard
1. Install with the Node-RED project's install script for Raspberry Pi (download, read, then run) or as a container.
2. It runs on port 1880; enable it at boot with sudo systemctl enable nodered.
3. Turn on admin authentication in settings before exposing it to the network.
4. Add nodes for GPIO, MQTT and dashboards from the palette manager.
Pitfalls: no password on the editor.
