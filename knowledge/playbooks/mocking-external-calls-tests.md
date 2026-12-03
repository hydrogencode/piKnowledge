title: Speed up tests by mocking external network calls
keywords: test mocking network, dis servis taklit etme, hizli guvenilir test
1. Identify which parts of the code make real network requests during a test run.
2. Replace those calls with a mock or stub that returns a predictable fixed response.
3. Run the test suite to confirm it no longer depends on the real external service being available.
4. Keep a smaller separate set of integration tests that do hit the real service occasionally.
Pitfalls: over-mocking can hide real integration problems that only show up once the actual external service is involved.
