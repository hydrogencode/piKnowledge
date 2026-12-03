title: Fetch exactly the data you need with GraphQL
keywords: graphql sorgu temelleri, ihtiyac kadar veri cekme, tek endpoint coklu veri
1. Send a GraphQL query describing exactly which fields you want from the available schema.
2. The server returns data shaped to match your query, not a fixed predetermined structure.
3. Use variables in a query instead of hardcoding values, for cleaner reusable requests.
4. Check the schema's documentation or explorer tool to see what fields and types are available.
Pitfalls: a deeply nested GraphQL query can be expensive for the server to resolve, even though it looks like one simple request.
