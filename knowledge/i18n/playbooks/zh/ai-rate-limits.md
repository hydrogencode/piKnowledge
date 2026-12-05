source: cce2630015e1
title: 处理API速率限制
keywords: rate limit api, istek sınırı model
1. 使用退避算法重试、将请求排队，在某个模型不可用时切换到备用模型。
Pitfalls: 错误发生后持续盲目重试。
