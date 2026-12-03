title: Use a circuit breaker to protect a failing dependency
keywords: circuit breaker failing dependency, gecici durdurma kurtarma zamani, yuk azaltma
1. Monitor the error rate of calls to a specific dependency.
2. Trip the circuit breaker to stop sending requests once errors exceed a threshold.
3. Allow periodic test requests through to check if the dependency has recovered.
4. Resume normal traffic once the dependency shows it's healthy again.
Pitfalls: continuing to send full traffic to an already-failing dependency, without a circuit breaker, can worsen the outage by preventing it from ever getting a chance to recover.
