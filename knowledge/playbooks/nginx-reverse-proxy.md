title: Put an app behind nginx (reverse proxy)
keywords: reverse proxy, ters vekil, proxy_pass, nginx proxy, flask nginx, node nginx, uygulamayı yayınla
1. Run the app on a local port (for example 5000) bound to localhost.
2. In the nginx server block add location / with proxy_pass to that local port and set Host and X-Forwarded-For headers.
3. For websockets also set the Upgrade and Connection headers and proxy_http_version 1.1.
4. Test with sudo nginx -t, reload, then open the site.
Pitfalls: the app listening only on another port; missing websocket headers.
