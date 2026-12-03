title: Speed up numeric work with NumPy arrays
keywords: numpy array temelleri, hizli sayisal islem, vektorel hesaplama python, numpy baslangic
1. Import numpy and create an array from a list with np.array.
2. Apply arithmetic operations directly to the whole array instead of looping over elements.
3. Use slicing and boolean indexing to select subsets of the data efficiently.
4. Check an array's shape and dtype when operations behave unexpectedly.
Pitfalls: mixing Python lists and NumPy arrays in the same expression can silently produce the wrong result type.
