title: Lower priority of heavy jobs
keywords: öncelik düşür, nice, ionice, arka plan iş
1. nice -n 10 and ionice -c3 keep long jobs from slowing the desktop.
Pitfalls: forgetting both CPU and disk priority.
