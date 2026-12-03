title: Test error handling with unittest's assertRaises
keywords: unittest assertraises, hata testi python, exception test etme, birim test
1. Import the TestCase class from unittest and write a test method inside a subclass.
2. Use assertRaises as a context manager around the code expected to raise an exception.
3. Specify the exact exception type expected, not a broad catch-all type.
4. Run the test suite with python -m unittest to confirm the error handling works as intended.
Pitfalls: catching too broad an exception type in the test can hide a different, unexpected error as a false pass.
