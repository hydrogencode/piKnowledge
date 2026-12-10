title: Diagnose WHand problems
keywords: teşhis yap, sorun ne, whand çalışmıyor, kurulum takıldı, neden çalışmıyor, sistem kontrolü
1. Run sudo whand-doctor; it checks power, temperature, disk, network, first-run packages, keys and services without changing anything.
2. Read the lines marked SORUN first and fix them in order (power and disk problems before software).
3. Report the findings to the user in plain words; never show key values.
Pitfalls: fixing software when the real cause is a weak power supply.
