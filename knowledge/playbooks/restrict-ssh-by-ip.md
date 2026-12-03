title: Restrict SSH access to specific IP addresses
keywords: ssh ip kisitlama, firewall seviyesinde erisim sinirlama, ek guvenlik katmani
1. Identify the specific IP addresses or ranges that genuinely need SSH access.
2. Add a firewall rule allowing SSH only from those addresses, denying it from everywhere else.
3. Test access from an allowed address to confirm the rule works as expected.
4. Update the rule whenever the legitimate list of addresses changes, such as a new office location.
Pitfalls: restricting access too narrowly without a backup plan can lock you out entirely if your own address changes unexpectedly, like through a new ISP assignment.
