title: Protect an API from abuse
keywords: rate limit, api koruma, istek sınırı
1. Limit requests per address or token (Flask-Limiter or nginx limit_req).
2. Return HTTP 429 with a retry time.
Pitfalls: limiting all users behind one NAT address.
