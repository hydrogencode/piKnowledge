source: 6ffe85c0f353
title: 将API数据导入电子表格
keywords: api verisi excel, veri çek tabloya, otomatik rapor, data to excel
1. 获取JSON，将字段展平为行，使用openpyxl或pandas写入。
2. 添加日期列并通过定时器每日追加。
3. 打开文件检查列是否正确。
Pitfalls: 嵌套的JSON字段会丢失。
