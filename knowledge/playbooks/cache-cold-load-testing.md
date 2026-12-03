title: Test both warm and cold cache scenarios under load
keywords: cache cold load test, sicak soguk cache senaryosu, gercekci yuk testi
1. Run a load test against the system with its cache already warmed up as usual.
2. Run a separate load test starting from a completely cold, empty cache.
3. Compare the results, since cold-cache performance often reveals a very different bottleneck.
4. Plan capacity based on the worse of the two scenarios, not just the warm-cache case.
Pitfalls: testing only with a warm cache can hide a serious performance problem that only shows up during a cache restart or a fresh deployment.
