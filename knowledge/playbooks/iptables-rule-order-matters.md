title: Understand why iptables rule order matters
keywords: iptables rule sirasi, kural onceligi, yanlissira engelleme
1. Remember that iptables evaluates rules from top to bottom, stopping at the first match.
2. Place more specific rules, like a targeted deny, before broader allow rules that would otherwise match first.
3. Review the full rule list in order when a rule doesn't seem to be taking effect.
4. Test rule changes carefully, since a misordered rule can either block too much or too little.
Pitfalls: a broad allow rule placed early in the list can make a later, more specific deny rule for the same traffic completely unreachable.
