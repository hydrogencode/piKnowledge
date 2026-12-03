title: Avoid routing traffic to dead servers with health checks
keywords: load balancer health check, sunucu durum kontrolu, trafik yonlendirme guvenligi
1. Configure the load balancer to periodically check each backend server's health endpoint.
2. Remove a server from rotation automatically once it fails enough consecutive checks.
3. Add it back automatically once it starts passing health checks again.
4. Make the health check endpoint lightweight, so the check itself doesn't become a burden.
Pitfalls: a health check that only confirms the server process is running, without checking it can actually serve requests, can miss a real outage.
