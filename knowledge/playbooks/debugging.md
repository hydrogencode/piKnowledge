title: Find bugs systematically
keywords: debug, hata ayıkla, bug bul, neden çalışmıyor, traceback, sorun bul
1. Read the full error and the last lines of the traceback first.
2. Reproduce with the smallest input; add prints or logging around the failing spot.
3. Check assumptions: paths, user, permissions, versions, environment.
4. Change one thing at a time and test after each change.
5. Use pdb (python3 -m pdb script.py) for step-by-step inspection.
Pitfalls: changing many things at once; guessing instead of reading the error.
