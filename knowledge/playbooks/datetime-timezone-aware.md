title: Avoid datetime bugs with timezone-aware objects
keywords: python datetime timezone, naive aware datetime farki, zaman dilimi hatasi
1. Create timezone-aware datetime objects by attaching a tzinfo, rather than leaving them naive.
2. Avoid comparing or subtracting a naive datetime with an aware one, since Python raises an error.
3. Store and log timestamps in UTC internally, converting to a local timezone only for display.
4. Use the zoneinfo module for accurate, up-to-date timezone rules instead of hardcoding offsets.
Pitfalls: mixing naive and aware datetimes throughout a codebase causes errors that only appear once both kinds meet in one comparison.
