title: Check code before handing it over
keywords: kod kontrol, code review, kodu gözden geçir, temiz kod, refactor
1. Run it once with real input and once with bad input.
2. Run a linter (pyflakes, shellcheck, eslint) and fix warnings.
3. Remove debug prints and unused code; add short comments where the reason is not obvious.
4. Tell the user how to run it and what it needs.
Pitfalls: untested edge cases; leftover debug output.
