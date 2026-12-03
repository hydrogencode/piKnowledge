title: Simplify SSH connections with a config file
keywords: ssh config dosyasi, host bazli ayar, kisayol ssh baglanti
1. Create or edit the SSH config file in your user's SSH configuration folder.
2. Add a Host entry with a short nickname, then specify the real hostname, user and port underneath.
3. Connect using just the nickname instead of typing the full connection details each time.
4. Add key file paths to the same entry if a specific host needs a particular SSH key.
Pitfalls: a typo in the config file's indentation or structure can cause an entry to silently not apply as expected.
