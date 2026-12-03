title: Mark test data so it's never mistaken for real data
keywords: test verisi etiketleme, ornek veri isaretleme, gercek veriyle karistirma onleme
1. Prefix test records with an obvious marker like TEST_ in names or identifiers.
2. Keep test data in a clearly separate file, folder or database from production data.
3. Add a check in scripts that process real data to skip or flag anything matching the test marker.
4. Delete or archive test data once it's no longer needed to avoid confusion later.
Pitfalls: test data left in a shared database without a clear marker can get included in real reports or exports by accident.
