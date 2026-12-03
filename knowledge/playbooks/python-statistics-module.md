title: Calculate basic statistics without NumPy
keywords: python statistics modulu, ortalama medyan hesaplama, standart sapma python, basit istatistik
1. Import the statistics module from Python's standard library.
2. Use mean, median and mode for quick summary values on small datasets.
3. Use stdev or pstdev for standard deviation, choosing sample or population as appropriate.
4. Prefer NumPy or pandas instead once datasets get large, since statistics is optimized for simplicity, not speed.
Pitfalls: stdev requires at least two data points and raises an error on a single-item dataset.
