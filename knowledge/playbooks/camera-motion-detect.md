title: Motion detection with the camera
keywords: hareket algılama, motion detection, güvenlik kamerası, security camera, kamera alarm, surveillance
1. Use the picamera2 library: compare small grayscale frames and trigger when enough pixels change.
2. Save a short clip or photo on motion with a timestamped name.
3. Ignore small changes (lighting) with a threshold and minimum area.
4. Delete old recordings automatically to avoid filling the disk.
5. Record only places the user is allowed to record.
Pitfalls: filling the disk; false alarms from light changes.
