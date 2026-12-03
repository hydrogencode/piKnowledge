title: Environment variables and PATH
keywords: environment variable, ortam değişkeni, PATH, export, bashrc, profile, değişken
1. Show a variable: echo "$NAME"; all: env.
2. Set for one command: NAME=value command; for the shell session: export NAME=value.
3. Make it permanent for a user by adding export lines to ~/.bashrc (interactive shells) or ~/.profile (login).
4. Services do not read .bashrc: set Environment= or EnvironmentFile= in the systemd unit.
5. Add a folder to PATH: export PATH="$HOME/.local/bin:$PATH".
Pitfalls: sudo drops most variables; cron and services have a minimal PATH; secrets in .bashrc are readable by the user's programs.
