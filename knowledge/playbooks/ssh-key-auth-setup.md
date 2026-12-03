title: Set up SSH key authentication
keywords: ssh key auth kurulumu, parola yerine anahtar, guvenli giris sunucu
1. Generate an SSH key pair on your local machine if you don't already have one.
2. Copy the public key to the server's authorized keys file using a tool like ssh-copy-id.
3. Test logging in with the key before making any other changes to login methods.
4. Disable password authentication on the server only after confirming key-based login works.
Pitfalls: disabling password login before confirming key-based login actually works can lock you out of the server entirely.
