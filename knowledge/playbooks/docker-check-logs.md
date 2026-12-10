title: See why a container fails
keywords: konteyner çalışmıyor, docker log
1. docker ps -a for exit codes, docker logs NAME for errors, check the image supports arm64.
Pitfalls: amd64-only images.
