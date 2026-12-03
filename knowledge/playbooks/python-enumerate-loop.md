title: Loop with both index and value using enumerate
keywords: python enumerate kullanimi, index ve deger birlikte, for dongu sayaci, python temelleri
1. Wrap an iterable with enumerate in a for loop to get index and value pairs together.
2. Pass a start argument to enumerate if counting should begin from a number other than zero.
3. Unpack the pair directly in the loop header instead of maintaining a separate counter variable.
4. Use enumerate instead of range(len(...)) for cleaner, more readable loops.
Pitfalls: forgetting to unpack both values from enumerate leaves the loop variable as a tuple instead of the expected value.
