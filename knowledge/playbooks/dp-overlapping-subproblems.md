title: Use dynamic programming for overlapping subproblems
keywords: dynamic programming overlapping subproblems, tekrar hesaplama onleme, polinom zaman
1. Identify whether your recursive problem recomputes the same subproblems repeatedly.
2. Store computed subproblem results instead of recalculating them each time.
3. Reuse stored results when the same subproblem is encountered again.
4. Compare runtime before and after to see the improvement from exponential toward polynomial time.
Pitfalls: a recursive solution without memoization for a problem with heavily overlapping subproblems can take exponentially longer than one that properly stores and reuses results.
