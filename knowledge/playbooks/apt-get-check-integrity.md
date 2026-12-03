title: Verify the package database with apt-get check
keywords: apt-get check kullanimi, paket veritabani bütünlüğü, kurulum olmadan kontrol
1. Run apt-get check to verify the package database's internal consistency.
2. Use this as a lightweight diagnostic step before a larger upgrade operation.
3. Investigate further with apt-get install -f if check reveals broken dependencies.
4. Treat a clean check result as one input among several when diagnosing package manager issues.
Pitfalls: a clean apt-get check result doesn't guarantee every individual package's files are intact, only that the dependency database itself is consistent.
