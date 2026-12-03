title: Send sensor readings over MQTT
keywords: mqtt gönder, publish sensor, paho mqtt, iot veri gönder
1. Use paho-mqtt in Python; connect with username and password to the broker.
2. Publish JSON with a timestamp on a clear topic; use retain for the latest value.
3. Reconnect automatically when the broker restarts.
Pitfalls: no reconnect logic.
