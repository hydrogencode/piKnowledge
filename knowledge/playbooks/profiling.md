title: Make slow code faster
keywords: yavaş kod, optimize, profiling, hızlandır kod, performance code, cprofile
1. Measure first: python3 -m cProfile -s cumtime script.py | head -30.
2. Fix the slowest part only; often it is I/O or a repeated computation.
3. Cache results, use better data structures (sets and dicts), and batch I/O.
4. Measure again to confirm the gain.
Pitfalls: optimizing without measuring.
