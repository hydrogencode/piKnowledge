title: Set up a firewall simply with ufw
keywords: ufw kurulumu, basit firewall ayari, port acma kapatma ubuntu
1. Install ufw if it isn't already present and check its current status.
2. Allow only the specific ports your services actually need, such as SSH and a web port.
3. Enable ufw once the needed rules are in place, since enabling too early can lock you out.
4. Review active rules periodically with ufw status to confirm nothing unexpected is open.
Pitfalls: enabling ufw before explicitly allowing your SSH port can immediately lock you out of a remote server.
