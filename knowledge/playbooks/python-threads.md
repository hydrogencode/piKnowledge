title: Do several things at once in Python
keywords: thread, eşzamanlı, concurrent, async, asyncio, paralel, arka planda çalıştır
1. Threads suit waiting on network or devices; use concurrent.futures.ThreadPoolExecutor for a pool.
2. For CPU-heavy work use ProcessPoolExecutor (the Pi has 4 cores).
3. asyncio suits many network connections in one thread.
4. Protect shared data with a Lock or a queue.Queue.
5. Stop threads cleanly with an Event.
Pitfalls: updating GUI from a worker thread; daemon threads killed mid-write.
