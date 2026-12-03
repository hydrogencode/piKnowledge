title: Make sure a missed scheduled job still runs with Persistent=true
keywords: systemd timer persistent, kacirilan gorev calistirma, zamanlanmis is, timer unit
1. Add Persistent=true to the [Timer] section of the timer unit file.
2. This makes the job run once at the next boot if the scheduled time was missed while the system was off.
3. Reload systemd and enable the timer after editing the unit file.
4. Check the timer's last trigger time with systemctl list-timers.
Pitfalls: without Persistent=true, a job scheduled during downtime is simply skipped until the next normal run.
