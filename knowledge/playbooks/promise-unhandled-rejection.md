title: Catch unhandled promise rejections before they're silently missed
keywords: promise unhandled rejection, yakalanmayan hata uyarisi, javascript async hata
1. Add a .catch handler to every promise chain that might reject.
2. Watch the console for unhandled rejection warnings during development.
3. Add a global handler for unhandled rejections in production to at least log them.
4. Treat an unhandled rejection warning as a bug to fix, not just background noise.
Pitfalls: an unhandled promise rejection can fail silently in some environments, meaning a real error goes completely unnoticed without an explicit catch or global handler.
