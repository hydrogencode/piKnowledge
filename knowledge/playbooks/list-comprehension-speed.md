title: Write faster loops with list comprehensions
keywords: python list comprehension, hizli dongu yazma, append yerine comprehension
1. Replace a loop that builds a list with append using an equivalent list comprehension.
2. Keep comprehensions short and readable; a loop is clearer once logic gets complex.
3. Use a generator expression instead of a list comprehension when you don't need the full list in memory.
4. Benchmark with perf_counter if performance actually matters for the specific case.
Pitfalls: a deeply nested comprehension trying to do too much at once becomes harder to read than the loop it replaced.
