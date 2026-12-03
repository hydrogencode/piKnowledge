title: Test code that calls the network
keywords: mock, test python, sahte api
1. unittest.mock.patch replaces the network call with a fake response in tests.
Pitfalls: tests hitting real services.
