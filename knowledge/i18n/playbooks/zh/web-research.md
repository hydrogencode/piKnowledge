source: 73b0a92134d1
title: 在网页上查找信息并进行报告
keywords: bul, araştır, search, find out, look up, research, haber, news, hava durumu, weather, vikipedi, wikipedia, fiyat, price, döviz, exchange rate, güncel, latest, kimdir, internetten
1. 优先选择快速的文本路径：使用带超时的 curl -fsSL 访问官方 API 或页面，然后读取文本（使用带 HTML 解析的 python，或已安装的 w3m -dump）。
2. 仅在页面需要 JavaScript、登录或用户希望在屏幕上看到时才使用浏览器。
3. 阅读实际来源；当任务要求提供最新信息（天气、价格、新闻、版本）时，切勿凭记忆回答。
4. 严格按照来源给出的数字进行引用，并附上单位及它们所指的时间。
5. 用用户的语言给出简短的回答，并附上来源名称；仅在被要求时才将其保存到文件中。
6. 如果某个网站显示验证码或阻止自动访问，请尝试其他官方来源；只有在没有其他来源时才询问用户。
Pitfalls: 缓存或过期的页面；误将登录墙当作内容；混淆日期和时区。
