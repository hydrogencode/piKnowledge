title: Run containers
keywords: docker run, konteyner çalıştır
1. docker run -d --name app -p 8080:80 --restart unless-stopped image; docker logs app.
2. Use volumes for data that must survive updates.
Pitfalls: data lost when the container is removed.
