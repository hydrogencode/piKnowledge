title: Test multiple inputs at once with pytest.mark.parametrize
keywords: pytest parametrize kullanimi, coklu girdi testi, tek fonksiyonla cok test
1. Decorate a test function with pytest.mark.parametrize and a list of input and expected output pairs.
2. Pytest runs the same test body once for each set of parameters automatically.
3. Give each parameter set a readable id if the default generated names aren't clear enough.
4. Use this instead of writing nearly identical test functions for each input case.
Pitfalls: a single parametrized test failing on one input case still reports as a separate failure, so check which specific case failed.
