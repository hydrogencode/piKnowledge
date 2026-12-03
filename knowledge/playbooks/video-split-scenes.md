title: Split a video at scene changes
keywords: sahne böl, scene detect, video parçala
1. PySceneDetect (scenedetect detect-content split-video) finds cuts automatically.
2. Or split by fixed length with -f segment -segment_time 60 -c copy.
Pitfalls: cuts landing between keyframes with -c copy.
