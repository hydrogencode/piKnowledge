title: Capture only relevant traffic with filtered tcpdump
keywords: tcpdump filtre kullanimi, host port protokol filtreleme, gereksiz trafik onleme
1. Run tcpdump with a filter expression specifying the host, port or protocol of interest.
2. Review the filtered output instead of scrolling through unrelated traffic.
3. Save the capture to a file for later analysis in a dedicated packet analysis tool if needed.
4. Narrow the filter further if the capture is still showing too much unrelated traffic.
Pitfalls: capturing without any filter on a busy network produces so much output that finding the relevant packets becomes impractical.
