title: Split audio at silences
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. Find silences with ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null -.
2. Cut at the reported times with -ss and -to.
3. Check each part's start and end.
Pitfalls: threshold too sensitive.
