title: Avoid relying on assert for real input validation
keywords: python assert validasyon icin degil, optimize modda silinme, gercek kontrol gerekliligi
1. Use assert statements for catching programmer errors and internal invariants during development.
2. Avoid relying on assert to validate actual untrusted input, such as user-provided data.
3. Write explicit if-checks and raise real exceptions for anything that must always be validated.
4. Remember that assert statements are removed entirely when Python runs with optimizations enabled.
Pitfalls: validating critical input only with assert means that validation silently disappears if the code is ever run with Python's optimization flag enabled.
