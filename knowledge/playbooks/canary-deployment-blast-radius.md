title: Limit risk with a canary deployment
keywords: canary deployment kullanimi, kucuk trafik testi, hata yayilimini sinirlama
1. Deploy the new version to a small fraction of servers or traffic first.
2. Monitor error rates and performance closely on that small canary group.
3. Roll the change out more broadly only once the canary group looks healthy.
4. Roll back quickly and only from the small canary group if problems appear.
Pitfalls: not monitoring the canary group closely enough defeats its purpose, since problems need to be caught there before wider rollout, not after.
