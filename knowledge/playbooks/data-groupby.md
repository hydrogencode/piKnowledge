title: Group and summarize data
keywords: gruplama, groupby, toplam ortalama
1. df.groupby('col').agg(total=('x','sum')) then sort.
Pitfalls: mixed types in the key.
