title: Avoid errors on missing properties with optional chaining
keywords: optional chaining kullanimi, null undefined guvenli erisim, javascript hata onleme
1. Use the ?. operator between property accesses in a chain that might be null or undefined.
2. Let the expression short-circuit to undefined instead of throwing an error partway through.
3. Combine with the nullish coalescing operator to provide a fallback value.
4. Use this specifically for genuinely optional data, not as a substitute for proper validation elsewhere.
Pitfalls: overusing optional chaining everywhere can silently swallow a bug where a value was actually supposed to always be present.
