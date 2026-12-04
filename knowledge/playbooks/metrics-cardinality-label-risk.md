title: Avoid high-cardinality labels in metrics systems
keywords: metrics cardinality high variability label risk, kullanici id etiketi, depolama patlamasi
1. Review your metric labels for any high-variability value like a user ID.
2. Remove or restructure labels that would cause cardinality to balloon unexpectedly.
3. Monitor your metrics system's cardinality periodically to catch an emerging issue early.
4. Choose a lower-cardinality alternative, like a bucketed value, where fine-grained detail isn't essential.
Pitfalls: adding a high-variability label like a user ID to a metric can cause cardinality to balloon unexpectedly, straining storage and query performance across the whole system.
