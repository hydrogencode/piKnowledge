title: Write a failing test that reproduces a bug before fixing it
keywords: bug reproduce test, fix oncesi test yazma, dogru sorunu cozme garanti
1. Write a test that captures the exact reported bug, confirming it currently fails.
2. Apply the fix you believe addresses the underlying cause.
3. Run the test again to confirm it now passes.
4. Keep the test in the suite afterward to catch any future regression of the same bug.
Pitfalls: fixing a bug without first reproducing it in a test risks fixing a similar-looking but different issue, leaving the original bug still present.
