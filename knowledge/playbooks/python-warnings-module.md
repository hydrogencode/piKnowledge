title: Flag deprecated usage without breaking code using warnings
keywords: python warnings modulu, deprecated uyarisi, hata olmadan bildirim
1. Import the warnings module and call warnings.warn with a message inside code you want to flag.
2. Choose an appropriate category, like DeprecationWarning, for the type of issue being flagged.
3. Let calling code continue running normally, since a warning doesn't stop execution like an exception.
4. Use the warnings filter settings to control whether warnings are shown, ignored or turned into errors during testing.
Pitfalls: warnings are easy to miss if nothing is actively watching stderr or configuring the warnings filter, so critical deprecations can go unnoticed for a long time.
