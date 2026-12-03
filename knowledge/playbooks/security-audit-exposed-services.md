title: Audit which services genuinely need external access
keywords: guvenlik denetimi acik servisler, disaridan erisim gereksinimi, saldiri yuzeyi kucultme
1. List every service currently reachable from outside your network.
2. Ask for each one whether external access is actually necessary for its intended use.
3. Move services that don't need external access behind a VPN or internal-only network instead.
4. Repeat this review periodically as new services get added over time.
Pitfalls: a service exposed temporarily for testing and then forgotten is a common way unnecessary external access quietly accumulates over time.
