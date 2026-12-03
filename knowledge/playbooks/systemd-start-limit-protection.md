title: Understand systemd's start-limit protection
keywords: systemd start limit, cok hizli yeniden baslama durdurma, crash loop koruma
1. Notice when a repeatedly crashing service stops restarting after several rapid failures.
2. Recognize this as systemd's built-in protection against an endless restart loop.
3. Fix the underlying crash cause rather than only resetting the failed state repeatedly.
4. Adjust StartLimitIntervalSec and StartLimitBurst in the unit file if the defaults don't fit the service's real needs.
Pitfalls: resetting the failed state over and over without fixing the actual crash just delays noticing a service that never actually recovers.
