title: MQTT broker with Mosquitto
keywords: mqtt, mosquitto, iot, broker, sensör verisi, publish subscribe
1. Install mosquitto and mosquitto-clients.
2. Newer versions accept only local connections by default; add a listener and a password file for network clients.
3. Test with mosquitto_sub -t 'test/#' -v in one terminal and mosquitto_pub -t test/x -m hello in another.
4. Use topic names like home/room/sensor.
Pitfalls: anonymous access open to the network.
