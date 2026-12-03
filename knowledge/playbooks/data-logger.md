title: Log sensor data reliably
keywords: veri kaydedici, data logger, sensör kaydı, ölçüm kaydet
1. One row per reading with an ISO timestamp; flush after each write.
2. Rotate files daily; keep the disk from filling.
3. Run as a service that restarts on failure.
Pitfalls: losing data on power cuts without flushing.
