title: Good logging in Python programs
keywords: logging, log tut, hata kaydı, debug, python log
1. Use the logging module with a format that includes time and level.
2. Log to a file with RotatingFileHandler so it does not grow forever.
3. Use levels: debug for details, info for progress, warning and error for problems.
4. Log exceptions with logger.exception inside except blocks.
Pitfalls: print statements lost when running as a service; huge log files.
