title: Talk between Pi and Arduino
keywords: arduino pi haberleşme, seri protokol
1. Send short text lines with a newline at the end; parse on both sides.
2. Wait about 2 seconds after opening the port because the Arduino resets.
Pitfalls: sending before the reset finishes.
