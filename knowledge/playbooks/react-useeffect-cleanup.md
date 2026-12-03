title: Clean up side effects with useEffect's return function
keywords: react useeffect cleanup, component unmount temizlik, side effect yonetimi
1. Set up a side effect, like a subscription or timer, inside useEffect.
2. Return a cleanup function from within useEffect that undoes the setup.
3. React calls the cleanup function automatically before the effect re-runs or the component unmounts.
4. Use this pattern to avoid leaving stale subscriptions or timers running after a component is gone.
Pitfalls: a useEffect that sets up a subscription without a matching cleanup function keeps that subscription running even after the component has unmounted.
