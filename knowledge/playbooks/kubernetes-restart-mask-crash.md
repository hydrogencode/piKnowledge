title: Investigate recurring pod restarts, don't just rely on auto-restart
keywords: kubernetes restart mask crash, tekrarlanan crash gozden kacirma, loglari inceleme
1. Check how often a specific pod has been restarting using kubectl.
2. Review logs from before each restart to understand the actual cause.
3. Treat frequent restarts as a signal needing investigation, not just resilience working as intended.
4. Fix the underlying crash cause rather than relying solely on the automatic restart.
Pitfalls: assuming automatic pod restarts mean everything is fine can hide a recurring crash that's quietly degrading service reliability without anyone noticing.
