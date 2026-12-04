title: Use trace span hierarchy to pinpoint latency sources
keywords: distributed trace span latency pinpoint, istek yayilimi, gecikme kaynagi bulma
1. Capture a distributed trace for a slow request you're investigating.
2. Examine the span hierarchy showing how the request propagated through services.
3. Identify which specific span or service introduced the most latency.
4. Use that finding to target your optimization or debugging effort precisely.
Pitfalls: trying to debug a slow request without distributed tracing often means guessing at which service is responsible, rather than pinpointing it directly through the trace's span hierarchy.
