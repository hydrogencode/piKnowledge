title: Understand that SELinux and AppArmor aren't interchangeable
keywords: selinux apparmor farki, mandatory access control, policy tasima sorunu
1. Recognize that both systems enforce mandatory access control but use different policy models.
2. Check which one, if any, is active on your specific Linux distribution.
3. Write policies using whichever system's actual syntax and tools are relevant to your OS.
4. Don't expect a policy written for one system to apply directly to the other.
Pitfalls: assuming a policy or tutorial written for SELinux will work unchanged on a system using AppArmor leads to confusing configuration failures.
