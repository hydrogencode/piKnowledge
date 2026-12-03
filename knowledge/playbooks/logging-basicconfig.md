title: Replace print statements with the logging module
keywords: python logging, print yerine log, log seviyesi ayarlama, hata kaydi
1. Call logging.basicConfig once near the start of the script to set the format and level.
2. Use the info, warning and error logging calls instead of print for different severities.
3. Set the level to DEBUG during development and raise it to INFO or WARNING for normal runs.
4. Direct logs to a file by passing a filename to basicConfig if console output isn't enough.
Pitfalls: calling basicConfig more than once has no effect after the first call in most Python versions.
