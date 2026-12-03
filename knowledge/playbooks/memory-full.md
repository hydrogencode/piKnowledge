title: Out of memory
keywords: bellek dolu, ram doldu, out of memory, oom, killed, bellek yetersiz
1. Check with free -h and find big users with ps aux --sort=-%mem | head.
2. dmesg shows 'Out of memory: Killed process' when the kernel stopped something.
3. Close browsers and heavy apps; add zram or swap.
4. Use lighter tools on 1 to 2 GB Pis.
Pitfalls: running several heavy apps at once.
