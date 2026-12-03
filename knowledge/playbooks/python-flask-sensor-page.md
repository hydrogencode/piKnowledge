title: Show sensor values on a web page
keywords: sensör web sayfası, canlı sıcaklık sitesi
1. Background thread reads the sensor; a JSON route returns latest values; the page polls every few seconds.
Pitfalls: reading the sensor on every request.
