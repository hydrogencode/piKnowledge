title: Fade in and out
keywords: fade, kararma, video geçiş, yavaşça aç
1. Video: -vf fade=t=in:st=0:d=1,fade=t=out:st=END-1:d=1 using the real duration.
2. Audio: -af afade=t=in:d=1,afade=t=out:st=END-1:d=1.
Pitfalls: wrong end time from guessing duration.
