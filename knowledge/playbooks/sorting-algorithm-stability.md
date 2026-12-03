title: Choose a sorting algorithm based on stability when needed
keywords: sorting algorithm stability, esit eleman sirasi, ikinci anahtara gore siralama
1. Check whether your use case requires preserving the relative order of equal elements.
2. Choose a stable sorting algorithm if that preservation matters.
3. Verify the specific sort function's stability guarantee in your language or library.
4. Test with a dataset containing intentional ties to confirm the expected behavior.
Pitfalls: using an unstable sort when sorting by one key while needing to preserve another key's original order can silently scramble that secondary ordering.
