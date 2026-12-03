title: Run long jobs and report progress
keywords: uzun iş, long task, ilerleme, progress, saatler süren, arka plan işi
1. Start long jobs in the background with logs (nohup or a transient systemd unit).
2. Check progress by reading the log tail periodically.
3. Estimate remaining time from progress so far.
4. Clean up temporary files at the end.
Pitfalls: jobs dying when the shell ends.
