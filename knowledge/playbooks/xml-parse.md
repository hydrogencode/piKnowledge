title: Read XML and HTML data
keywords: xml, xml parse, rss, html veri, lxml, elementtree
1. Use xml.etree.ElementTree for simple XML and lxml for large or messy files.
2. Handle namespaces explicitly in queries.
3. For RSS feeds, the feedparser library is easier.
Pitfalls: namespaces making find() return nothing.
