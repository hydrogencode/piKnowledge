title: Check for undervoltage or throttling with vcgencmd
keywords: vcgencmd get_throttled, undervoltage kontrolu, throttling tespiti pi
1. Run vcgencmd get_throttled and note the returned hexadecimal value.
2. Decode the bits in that value to see whether undervoltage or thermal throttling has occurred.
3. Treat a nonzero result from this check as a strong clue behind unexplained instability.
4. Address the root cause, usually a better power supply or improved cooling, rather than ignoring the warning.
Pitfalls: a value showing throttling occurred in the past doesn't necessarily mean it's happening right now; check again under current load to confirm.
