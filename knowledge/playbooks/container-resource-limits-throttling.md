title: Set container resource limits based on real usage
keywords: container resource limits throttling, dusuk limit sorunu, kapasite varken kisitlama
1. Monitor actual resource usage of your container under realistic load.
2. Set resource limits based on that observed usage, with reasonable headroom.
3. Watch for throttling or kills that happen despite available host capacity.
4. Adjust limits if they're found to be too restrictive for genuine peak usage.
Pitfalls: setting a container's resource limit too conservatively can cause it to be throttled or killed under load even when the host machine has plenty of unused capacity overall.
