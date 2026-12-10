title: Open a shell in a container
keywords: konteynere gir, docker exec
1. docker exec -it NAME sh (or bash if present).
Pitfalls: changes inside lost on recreate.
