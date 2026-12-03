title: Understand split-horizon DNS behavior
keywords: split horizon dns, ic dis farkli dns sonucu, dns yapilandirma notu
1. A split-horizon DNS setup returns different answers for the same domain name depending on the requester's location.
2. This is commonly used so an internal network reaches a service's local address while outside users reach its public one.
3. Troubleshooting connectivity issues sometimes requires checking which DNS view a client actually used.
4. Document which domains use split-horizon DNS, since it can confuse anyone unaware of the setup.
Pitfalls: a device that roams between inside and outside the network can get a stale cached result from the wrong view until its cache expires.
