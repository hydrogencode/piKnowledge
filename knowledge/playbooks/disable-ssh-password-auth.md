title: Reduce attack surface by disabling SSH password login
keywords: ssh password auth devre disi, saldiri yuzeyi azaltma, key only giris
1. Confirm key-based SSH login is fully working before making this change.
2. Edit the SSH server configuration to set PasswordAuthentication to no.
3. Restart the SSH service for the change to take effect.
4. Keep an alternate access method available, like console access, in case something goes wrong.
Pitfalls: making this change over an SSH session without a tested fallback can leave you unable to reconnect if anything about the key setup was wrong.
