title: Combine interfaces into one segment with a network bridge
keywords: network bridge olusturma, arayuz birlestirme, sanal makine ag paylasimi
1. Create a bridge interface that logically joins two or more network interfaces together.
2. Attach the bridge to a virtual machine's network interface to let it share the host's physical connection.
3. Configure the bridge with appropriate addressing so devices on it can communicate as expected.
4. Check that bridged traffic passes through correctly with a simple ping test after setup.
Pitfalls: a misconfigured bridge can accidentally expose a virtual machine directly to the physical network in ways you didn't intend.
