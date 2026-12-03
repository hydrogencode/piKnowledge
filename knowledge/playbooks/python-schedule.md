title: Run Python jobs on a schedule
keywords: python zamanla, schedule, periyodik görev
1. For reliability use a systemd timer that runs the script.
2. Inside a long-running program, the schedule package or a sleep loop works.
Pitfalls: drift and crashes in sleep loops.
