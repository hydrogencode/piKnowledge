title: Install Docker on a Pi
keywords: docker, container, konteyner, docker kur, docker compose, compose
1. Install Docker from Docker's official Debian repository or Debian's own docker package; compose is the docker compose plugin.
2. Add the user to the docker group (equivalent to root access; only for trusted users).
3. Test with docker run --rm hello-world.
4. Use images built for arm64 (or armhf on 32-bit OS).
Pitfalls: x86-only images failing with exec format error; Docker bypassing ufw for published ports.
