title: Get predictable output formatting with printf
keywords: printf kullanimi, echo yerine printf, tutarli bicimlendirme shell
1. Use printf with a format string instead of echo when output needs to be predictable across shells.
2. Specify format specifiers like %s and %d explicitly for strings and numbers.
3. Avoid relying on echo's handling of backslash escapes, which varies between shells.
4. Use printf in scripts meant to run reliably across different environments.
Pitfalls: echo's default behavior with special characters differs enough between shells that a script tested in one might behave differently in another.
