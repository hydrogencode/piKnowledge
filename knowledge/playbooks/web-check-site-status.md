title: Check whether a site works
keywords: site açılıyor mu, site çöktü mü
1. curl -sS -o /dev/null -w '%{http_code}' URL plus a DNS lookup.
Pitfalls: testing only from one network.
