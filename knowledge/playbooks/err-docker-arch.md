title: Docker image wrong architecture
keywords: exec format docker, platform mismatch, arm64 imaj
1. Use images with linux/arm64 variants; check with docker manifest inspect.
Pitfalls: amd64-only images.
