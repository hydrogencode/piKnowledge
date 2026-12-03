title: Skip unnecessary re-renders with React's memo
keywords: react memo kullanimi, gereksiz render atlama, performans optimizasyonu react
1. Wrap a component with memo if it tends to receive the same props repeatedly.
2. Let React skip re-rendering that component when its props haven't actually changed.
3. Confirm the props passed are stable, since a new object or function reference each render defeats the optimization.
4. Measure actual rendering performance before and after, since memo isn't always a meaningful improvement.
Pitfalls: wrapping a component in memo while still passing it a brand-new object or function reference on every parent render completely defeats the optimization.
