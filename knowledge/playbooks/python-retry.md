title: Retry failing operations
keywords: tekrar dene, retry, hata tekrar
1. Retry a few times with growing waits (1, 2, 4 seconds); stop on permanent errors like 404.
Pitfalls: infinite retry loops.
