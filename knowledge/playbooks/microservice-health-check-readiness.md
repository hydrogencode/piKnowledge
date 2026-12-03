title: Make a health check verify real readiness, not just liveness
keywords: microservice health check readiness, sadece calisiyor degil hazir, yanlis trafik yonlendirme
1. Design a health check endpoint that verifies actual readiness to serve requests, like a database connection check.
2. Avoid a health check that only confirms the process itself is running.
3. Configure your orchestrator to use this readiness check before routing traffic.
4. Test the health check's behavior specifically when a dependency is down.
Pitfalls: a health check that only confirms the process is alive, without checking actual readiness, can let an orchestrator route traffic to an instance that's running but genuinely broken.
