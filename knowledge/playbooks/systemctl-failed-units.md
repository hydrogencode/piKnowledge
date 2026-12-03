title: Find failed services after boot with systemctl --failed
keywords: systemctl failed, acilista servis hatasi, basarisiz unit bulma, boot sorunu
1. Run systemctl --failed to list every unit that did not start successfully.
2. Check the status of a failed unit with systemctl status for details on why it failed.
3. Read the relevant journal entries with journalctl -u for that unit's full error output.
4. Fix the underlying cause, then reset the failed state with systemctl reset-failed.
Pitfalls: a unit can show failed simply because a dependency it needs never started either; check dependencies first.
