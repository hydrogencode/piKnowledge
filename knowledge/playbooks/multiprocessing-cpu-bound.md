title: Scale CPU-bound work with multiprocessing
keywords: python multiprocessing kullanimi, cpu yogun is paralel, ayri process calistirma
1. Import multiprocessing and create a Pool sized to the number of available CPU cores.
2. Use pool.map to distribute a CPU-heavy function call across multiple processes.
3. Prefer multiprocessing over threading specifically for work that's limited by computation, not waiting.
4. Watch memory use, since each process has its own separate memory space rather than sharing one.
Pitfalls: passing large objects between processes can be slow, since data has to be serialized and copied rather than shared directly.
