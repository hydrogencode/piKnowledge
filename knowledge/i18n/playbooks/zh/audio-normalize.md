source: aa98f4038659
title: Make audio volume even
keywords: ses seviyesi, normalize, ses yükselt, loudnorm
1. -af loudnorm=I=-16:TP=-1.5 targets a standard loudness for online video.
2. For quick boosts use volume=2 but watch for clipping.
Pitfalls: clipping from simple gain.
