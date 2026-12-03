title: Run your own password vault with Vaultwarden
keywords: vaultwarden, bitwarden self hosted, sifre yoneticisi kur, parola kasasi, kendi sunucunda sifre
1. Run the Vaultwarden container and put it behind HTTPS, since browser extensions refuse plain HTTP logins.
2. Set an admin token environment variable to reach the admin panel for inviting the first users.
3. Install the Bitwarden app or browser extension and point its server URL to your Vaultwarden address.
4. Back up the data folder regularly, since it holds every saved password.
Pitfalls: losing the data folder without a backup means every saved password is gone for good.
