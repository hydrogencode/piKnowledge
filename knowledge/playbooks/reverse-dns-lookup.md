title: Find a hostname from an IP with reverse DNS
keywords: reverse dns lookup, ip adresinden hostname bulma, ters dns sorgusu
1. A reverse DNS lookup queries the PTR record associated with an IP address.
2. Tools like dig or nslookup can perform this lookup with the appropriate flag.
3. Not every IP address has a PTR record configured, so the lookup can return nothing.
4. Reverse DNS is often used in mail server configuration to help verify sender legitimacy.
Pitfalls: a missing or mismatched PTR record is a common reason outgoing mail from a home server gets flagged as spam.
