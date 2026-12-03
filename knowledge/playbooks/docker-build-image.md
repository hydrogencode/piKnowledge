title: Build your own image
keywords: dockerfile, imaj oluştur, docker build
1. Small base image, copy requirements first for caching, non-root user, explicit CMD.
Pitfalls: huge images and root users.
