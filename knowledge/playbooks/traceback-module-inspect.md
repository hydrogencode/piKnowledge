title: Inspect exceptions programmatically with the traceback module
keywords: traceback modulu kullanimi, hata ayrintisi inceleme, exception formatlama python
1. Import traceback and catch an exception in a try block as usual.
2. Use traceback.format_exc to get the full traceback as a string instead of just printing it.
3. Log or store the formatted traceback for later review instead of only showing it on screen.
4. Use traceback.print_exc during debugging when you want it printed immediately.
Pitfalls: logging only the exception's message without the traceback often leaves out exactly the information needed to find the real cause.
