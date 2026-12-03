title: Pass API keys in headers instead of the URL
keywords: api key header kullanimi, url parametresinde anahtar sakinca, guvenli key gonderimi
1. Check the API's documentation for the expected header name to send the key in.
2. Set the key as a request header rather than appending it to the URL as a query parameter.
3. Avoid logging full request URLs on a server that still receives keys this way from older clients.
4. Rotate a key immediately if you discover it was accidentally logged anywhere.
Pitfalls: a key embedded in a URL can end up stored in browser history, proxy logs and referrer headers, all places a header-based key avoids.
