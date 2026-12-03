title: Tune how long an idle connection stays open with TCP keepalive
keywords: tcp keepalive ayari, bos baglanti suresi, bagimli olmayan baglanti tespiti
1. Check the operating system's current TCP keepalive interval and timeout settings.
2. Adjust the interval if connections are being dropped too quickly or kept alive too long unnecessarily.
3. Enable keepalive specifically on long-lived connections where detecting a dead peer matters.
4. Test the new settings under a scenario that simulates a genuinely dropped connection.
Pitfalls: a keepalive interval set too long means a dead connection can sit unnoticed for a long time before anything detects it.
