title: Charts, logs and data
keywords: grafik, chart, graph, plot, çiz, veri, data, csv, excel, istatistik, statistics, log, kaydet, ölç, measure, monitor, izle, dashboard, grafiğ, grafiği, çizelge
1. Collect data into a CSV with a header line and a timestamp column (date -Iseconds), one row per measurement.
2. Plot with matplotlib (python3-matplotlib): read the CSV, label the axes with units, save as PNG; use plt.savefig, not plt.show, when there is no screen.
3. For a live page, serve a small HTML page that reloads the PNG or draws with a JavaScript chart library from local files.
4. For long logging use a systemd service or timer, not a shell loop in the foreground.
5. Look at the produced chart image to check it shows real data and readable labels.
Pitfalls: matplotlib needs a non-GUI backend without a display (matplotlib.use('Agg')); CSV with mixed decimal separators; time zone mix-ups.
