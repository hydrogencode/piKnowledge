title: CAN bus with a Pi
keywords: can bus, obd, araç verisi, mcp2515
1. An MCP2515 HAT with the matching dtoverlay gives a can0 interface; set bitrate with ip link.
2. Use candump and cansend from can-utils to test.
3. Only connect to vehicles and systems the user owns.
Pitfalls: wrong bitrate.
