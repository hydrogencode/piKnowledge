title: Combine items into one value with functools.reduce
keywords: functools reduce kullanimi, iterable tek deger birlestirme, python fonksiyonel
1. Import reduce from functools and provide a binary function and an iterable.
2. Reduce applies the function cumulatively across the iterable, left to right.
3. Provide an initial value as a third argument if the iterable might be empty.
4. Use reduce for genuinely cumulative operations, favoring a plain loop when that's clearer.
Pitfalls: calling reduce on an empty iterable without providing an initial value raises an error instead of returning a sensible default.
