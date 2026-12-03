title: Analyze tables with pandas
keywords: pandas, csv analizi, veri analizi, data analysis, tablo, excel oku, istatistik
1. Install python3-pandas; read with pd.read_csv or pd.read_excel (needs openpyxl).
2. Look at the head, the column info and the describe summary of the table first.
3. Clean: drop or fill missing values, convert types and dates.
4. Group and summarize with groupby; save results to CSV or Excel.
5. Plot with df.plot and matplotlib (Agg backend without a display).
Pitfalls: large files exceeding the Pi's memory; mixed decimal separators.
