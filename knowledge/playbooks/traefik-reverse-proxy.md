title: Route multiple services through one address with Traefik
keywords: traefik, reverse proxy kurulumu, tek adresten servisler, docker etiket yonlendirme
1. Run Traefik as a container with access to the Docker socket so it can discover other containers.
2. Add routing labels to each service container that define its hostname and port.
3. Enable the automatic certificate resolver if services should be reachable over HTTPS.
4. Check the Traefik dashboard to confirm each service's route is registered correctly.
Pitfalls: giving a proxy container access to the Docker socket is a security-sensitive step; limit who can reach it.
