title: Blur part of a video
keywords: bulanıklaştır, yüz gizle, blur video, plaka gizle
1. Crop the region, blur it with boxblur, then overlay it back at the same position with a filter_complex.
2. For moving faces, detect per frame with OpenCV instead.
Pitfalls: region drifting off the subject.
