title: Share test setup with pytest fixtures
keywords: pytest fixture kullanimi, test setup paylasma, tekrarlanan kod onleme test
1. Define a function decorated with @pytest.fixture that returns or yields the shared setup.
2. Request the fixture by name as a parameter in any test function that needs it.
3. Use yield inside a fixture to run cleanup code after the test finishes.
4. Scope a fixture to module or session level if it's expensive and safe to reuse across tests.
Pitfalls: a fixture scoped too broadly can leak state between tests that expect a fresh setup each time.
