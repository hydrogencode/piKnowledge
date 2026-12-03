title: Share folders between Linux machines (NFS)
keywords: nfs, nfs share, linux paylaşım, network mount
1. Install nfs-kernel-server; export a folder in /etc/exports to the local subnet only.
2. Apply with sudo exportfs -ra; clients mount with the nfs type.
3. Match user IDs between machines or files appear with wrong owners.
Pitfalls: exporting to everyone; UID mismatches.
