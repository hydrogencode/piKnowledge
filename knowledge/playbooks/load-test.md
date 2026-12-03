title: Check how much traffic a service handles
keywords: yük testi, load test, stres testi, benchmark, kaç kullanıcı, performance test
1. Use a tool like hey or wrk (or ab from apache2-utils) against the local service.
2. Start small and increase; watch CPU, memory and temperature with htop and vcgencmd.
3. Test only services the user owns.
4. Report requests per second and error rates.
Pitfalls: load testing other people's servers; overheating the Pi.
