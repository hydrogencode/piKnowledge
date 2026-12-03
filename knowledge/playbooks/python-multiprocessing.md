title: Use all CPU cores in Python
keywords: multiprocessing, çoklu çekirdek, paralel python
1. concurrent.futures.ProcessPoolExecutor maps a function over items in parallel.
2. Guard the start with if __name__ == '__main__'.
3. On a Pi 4, four workers max; watch memory.
Pitfalls: running out of RAM with big inputs.
