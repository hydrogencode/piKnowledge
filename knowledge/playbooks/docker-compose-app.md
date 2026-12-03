title: Run an app with Docker Compose
keywords: docker compose, compose dosyası, yaml, servisleri çalıştır, multi container
1. Write a compose YAML file with services, image, ports, volumes and restart: unless-stopped.
2. Start with docker compose up -d; logs with docker compose logs -f; stop with docker compose down.
3. Keep data in named volumes or bind mounts so it survives updates.
4. Update with docker compose pull then up -d.
Pitfalls: data lost by not using volumes; port clashes with services on the host.
