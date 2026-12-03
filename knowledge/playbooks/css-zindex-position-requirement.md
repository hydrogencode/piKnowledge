title: Understand why z-index needs a position value to work
keywords: css z-index position gereksinimi, static eleman etkisizligi, katman sirasi
1. Check the element's position property before expecting z-index to have any effect.
2. Set position to relative, absolute, fixed or sticky, since the default static value ignores z-index.
3. Re-check the stacking order once position is set correctly.
4. Keep z-index values organized and documented in larger projects to avoid escalating arbitrary high numbers.
Pitfalls: adding a z-index value to an element that's still using the default static position has no visible effect at all, which confuses many people trying it for the first time.
