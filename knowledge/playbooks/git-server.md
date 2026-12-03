title: Host git repositories on the Pi
keywords: git server, gitea, kendi github, self hosted git, repository server
1. Simplest: bare repositories over SSH (git init --bare in a folder; clone with USER@PI:path).
2. For a web interface use Gitea (official ARM binary or container).
3. Back up the repositories folder regularly.
Pitfalls: running Gitea with SQLite on a failing SD card without backups.
