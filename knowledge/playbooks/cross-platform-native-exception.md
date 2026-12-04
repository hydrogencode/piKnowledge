title: Expect some features to need native code despite shared codebase
keywords: cross platform shared code native exception, ortak kod sinirlamasi, platform ozel ozellik
1. Identify platform-specific features your app needs that might not be covered by the shared framework.
2. Plan for separate native implementation of those specific features where needed.
3. Use the shared codebase for common functionality to save development time elsewhere.
4. Budget development time accounting for this mixed approach rather than assuming full code sharing.
Pitfalls: assuming a cross-platform framework's shared codebase covers every feature can lead to an unplanned scramble when a platform-specific feature actually requires separate native implementation.
