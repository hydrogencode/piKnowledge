title: Two videos side by side
keywords: yan yana video, karşılaştırma videosu, hstack
1. Scale both to the same height, then use hstack (or vstack for top and bottom) in filter_complex.
2. Pick one audio track with -map.
Pitfalls: different heights breaking hstack.
