title: Catch gradual thermal throttling before it's obvious
keywords: pi termal throttling kademeli, performans dususu erken fark etme, sicaklik izleme
1. Monitor the Pi's temperature periodically during sustained workloads, not just at idle.
2. Watch for a gradual performance decline that starts before any obvious warning appears.
3. Check vcgencmd's throttling status to confirm whether thermal limiting has actually begun.
4. Improve cooling proactively if temperatures regularly approach the throttling threshold under normal use.
Pitfalls: waiting for an obvious slowdown before investigating cooling means performance has likely already been degraded for a while.
