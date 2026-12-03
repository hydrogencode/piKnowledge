title: Keep net labels consistent across multi-sheet schematics
keywords: coklu sayfa semantik tutarlilik, net label esleme, buyuk devre tasarimi
1. Use identical net label names for connections that should link across different schematic sheets.
2. Double-check spelling and capitalization, since a small mismatch breaks the intended connection silently.
3. Run the design's electrical rule check to catch any unconnected or mismatched net labels.
4. Document the overall sheet structure for complex designs, so connections between sheets are easy to trace.
Pitfalls: a single typo in a net label across sheets creates two separate, unconnected nets that look connected at a glance.
