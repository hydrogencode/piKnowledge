title: Understand Prometheus's pull-based metrics model
keywords: prometheus pull model freshness, cekme tabanli sistem, kayip veri anlayisi
1. Research how Prometheus scrapes targets at a configured interval.
2. Compare this pull-based approach against a push-based metrics system.
3. Consider how this affects your understanding of metric freshness and missing data.
4. Apply this understanding when troubleshooting a gap in expected metric data.
Pitfalls: assuming metrics arrive the instant an event happens, as with a push-based system, overlooks how Prometheus's pull-based scraping interval actually shapes metric freshness and gaps.
