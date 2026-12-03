title: Draw and animate with HTML canvas
keywords: canvas, javascript animasyon, html5 oyun, çizim, animation, requestanimationframe
1. Get the context with getContext('2d') and draw in a requestAnimationFrame loop.
2. Scale the canvas for high-DPI screens.
3. Separate update and draw steps; use time deltas for smooth motion.
4. Test in Chromium; check the console for errors.
Pitfalls: setInterval timing jitter; blurry canvas on high-DPI.
