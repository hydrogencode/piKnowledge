title: Read CSV files by column name with DictReader
keywords: csv dictreader, python csv okuma, sutun adiyla veri okuma, tablo dosyasi isleme
1. Open the CSV file and pass it to csv.DictReader instead of the plain reader.
2. Access each row's values by column name rather than by numeric position.
3. Use DictWriter the same way to write rows back out with matching column names.
4. Set the delimiter parameter if the file uses something other than a comma.
Pitfalls: DictReader assumes the first row is a header; pass fieldnames explicitly if the file lacks one.
