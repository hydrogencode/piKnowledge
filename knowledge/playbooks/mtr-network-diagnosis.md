title: Diagnose network hops with mtr
keywords: mtr komutu, ag tanisi, hop gecikme olcme, ping traceroute birlesimi
1. Run mtr followed by a target address to see a continuously updating hop-by-hop view.
2. Watch the loss and latency columns to spot which hop introduces the problem.
3. Let it run for a minute or more, since a single bad reading can be a brief fluctuation.
4. Use mtr -report for a non-interactive summary suitable for logging or sharing.
Pitfalls: a hop in the middle showing loss doesn't always mean a real problem, since some routers deprioritize the diagnostic packets mtr sends.
