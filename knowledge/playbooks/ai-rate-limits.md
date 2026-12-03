title: Handle API rate limits
keywords: rate limit api, istek sınırı model
1. Retry with backoff, queue requests, switch to a backup model when one is unavailable.
Pitfalls: hammering after errors.
