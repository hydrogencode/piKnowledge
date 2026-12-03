title: Fully prevent a unit from starting with systemctl mask
keywords: systemctl mask kullanimi, tamamen devre disi birakma, disable farki
1. Run systemctl mask followed by the unit name to prevent it from starting even manually.
2. Understand that masking links the unit to /dev/null, which is stronger than a normal disable.
3. Use mask for a unit that should never run under any circumstance on that system.
4. Reverse it with systemctl unmask once the unit should be allowed to run again.
Pitfalls: a masked unit can confuse troubleshooting, since systemctl start will fail with an error that isn't always obviously about masking.
