title: Confirm nothing unexpected is exposed with an external port scan
keywords: port scan disaridan kontrol, acik port tarama, beklenmedik servis tespiti
1. Run a port scan against your server's public address from outside your own network.
2. Compare the open ports found against the list of services you actually intend to expose.
3. Investigate and close any port that shouldn't be open.
4. Repeat this check periodically, especially after installing new software.
Pitfalls: scanning only from inside your own network can miss ports that a firewall correctly blocks internally but accidentally exposes externally, or vice versa.
