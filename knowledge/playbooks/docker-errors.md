title: Common Docker problems
keywords: docker hatası, exec format error docker, permission denied docker socket, container çalışmıyor
1. exec format error: the image is not built for ARM; find an arm64 tag.
2. permission denied on the socket: the user is not in the docker group (log in again after adding).
3. Container exits at once: docker logs NAME.
4. Port in use: change the published port.
Pitfalls: x86 images.
