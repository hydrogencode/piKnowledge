title: Guarantee database connections close with a context manager
keywords: veritabani baglanti context manager, otomatik kapatma python, guvenli db erisimi
1. Wrap database connection or cursor creation in a with statement.
2. Run queries inside the with block as usual.
3. The connection or cursor closes automatically when the block exits, even if an exception occurred.
4. Avoid manually calling close in a way that can be skipped if an error happens first.
Pitfalls: manually closing a connection only at the end of a function, without a context manager or try/finally, leaves it open if an earlier line raises an exception.
