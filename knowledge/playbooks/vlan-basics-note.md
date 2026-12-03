title: Understand VLANs for network segmentation
keywords: vlan temelleri, ag bolme, misafir ag ayirma, sanal lan
1. A VLAN logically separates devices on the same physical switch into distinct broadcast domains.
2. Devices on different VLANs can't talk directly without a router or firewall rule allowing it.
3. A common use is isolating guest or IoT devices from the main home network.
4. VLAN tagging requires switches and routers that support 802.1Q to work correctly end to end.
Pitfalls: a managed switch's port needs explicit VLAN tagging configuration, or devices plugged into it may not reach any network at all.
