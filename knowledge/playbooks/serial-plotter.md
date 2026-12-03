title: Plot sensor data live
keywords: canlı grafik, live plot, serial plot, sensör grafiği, gerçek zamanlı grafik
1. Read values (serial or sensor), append to a deque of fixed length.
2. Redraw a matplotlib figure with FuncAnimation, or serve a small web page with a JavaScript chart.
3. Without a display, update a PNG every few seconds.
Pitfalls: plotting every single value too fast.
