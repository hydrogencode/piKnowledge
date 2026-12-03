title: Configure sudo safely
keywords: sudo, sudoers, visudo, şifresiz sudo, passwordless, yönetici, admin rights, root
1. Edit sudo rules only with visudo (a separate rule file per purpose); visudo checks the syntax before saving.
2. Allow exactly one command without a password prompt instead of everything; name the full path of that command in the rule.
3. Give full rules only to trusted admin users; prefer the narrowest command list.
4. Rule file names must not contain a dot or tilde and the files should be mode 440.
5. Test with sudo -l -U USER to see what the user may run.
Pitfalls: a syntax error in sudoers locks out sudo (always use visudo); wildcards that allow more than intended.
