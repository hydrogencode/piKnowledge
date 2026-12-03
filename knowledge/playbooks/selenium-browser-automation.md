title: Automate a real browser with Selenium
keywords: selenium otomasyonu, tarayici kontrolu python, javascript sayfa kazima, otomatik tiklama
1. Install selenium and a matching browser driver for the browser you want to control.
2. Create a driver instance and use get to load a page, then interact with elements by selector.
3. Use explicit waits to pause until an element appears, rather than a fixed sleep delay.
4. Close the driver when done to release the browser process.
Pitfalls: pages that change their layout frequently break selectors; prefer stable attributes over fragile ones when possible.
