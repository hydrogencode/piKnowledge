title: Understand DNS over HTTPS for private lookups
keywords: dns over https, sifreli dns sorgusu, dns gizlilik, dot doh farki
1. DNS over HTTPS encrypts domain name lookups inside a normal HTTPS connection.
2. This can prevent devices on the same local network from seeing which domains are being resolved.
3. It can also bypass network-level DNS filtering, like a local ad blocker or parental control list.
4. Some browsers and operating systems let you choose a specific DoH provider in their settings.
Pitfalls: enabling DoH can break local DNS features like a Pi-hole style blocker unless it's explicitly configured to route through it.
