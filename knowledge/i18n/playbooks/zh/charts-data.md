source: d0fe5608c1be
title: 图表、日志和数据
keywords: grafik, chart, graph, plot, çiz, veri, data, csv, excel, istatistik, statistics, log, kaydet, ölç, measure, monitor, izle, dashboard, grafiğ, grafiği, çizelge
1. 将数据收集到带有标题行和时间戳列（date -Iseconds）的 CSV 中，每次测量占一行。
2. 使用 matplotlib (python3-matplotlib) 绘图：读取 CSV，为带有单位的轴添加标签，保存为 PNG；在没有屏幕时使用 plt.savefig，而不是 plt.show。
3. 对于实时页面，提供一个小型的 HTML 页面，用于重新加载 PNG 或使用本地文件的 JavaScript 图表库进行绘制。
4. 对于长期日志记录，请使用 systemd 服务或定时器，而不是前台的 shell 循环。
5. 查看生成的图表图像，检查它是否显示真实数据和可读的标签。
Pitfalls: matplotlib needs a non-GUI backend without a display (matplotlib.use('Agg')); CSV with mixed decimal separators; time zone mix-ups.
