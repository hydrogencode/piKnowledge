title: Measure real network throughput with iperf3
keywords: iperf3 kullanimi, ag hiz testi, throughput olcme, yerel ag performans testi
1. Run iperf3 -s on one machine to start it as a server.
2. Run iperf3 -c with the server's address on the other machine to start the test.
3. Compare the measured throughput against the expected link speed to spot a bottleneck.
4. Use -R to test the reverse direction, since upload and download speed can differ.
Pitfalls: testing over wifi introduces variability; run a wired test too before blaming the network hardware.
