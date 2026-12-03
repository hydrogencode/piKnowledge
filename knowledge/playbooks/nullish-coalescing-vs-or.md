title: Use nullish coalescing instead of OR for real fallbacks
keywords: nullish coalescing or operator farki, sifir falsy deger sorunu, dogru varsayilan
1. Use the ?? operator when you only want a fallback for null or undefined values.
2. Avoid using the logical OR operator for this purpose, since it also triggers on other falsy values.
3. Test specifically with a value of zero or an empty string to confirm the correct operator is being used.
4. Choose OR deliberately only when you genuinely want any falsy value to trigger the fallback.
Pitfalls: using OR instead of nullish coalescing can incorrectly replace a legitimate value of zero or an empty string with an unwanted fallback.
