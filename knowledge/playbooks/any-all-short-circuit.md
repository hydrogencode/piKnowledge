title: Check conditions efficiently with any and all
keywords: python any all kullanimi, kisa devre kontrol, koşul listesi kontrolu
1. Pass an iterable of boolean-like values to any to check if at least one is true.
2. Pass an iterable to all to check if every value is true.
3. Both functions stop checking as soon as the result is determined, saving time on long iterables.
4. Combine with a generator expression to check a condition across items without building an intermediate list.
Pitfalls: passing an empty iterable to all returns True by default, which can surprise code expecting a false result.
