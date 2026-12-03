title: Find a package by description with apt-cache search
keywords: apt-cache search kullanimi, paket adi bilmeden arama, paket bulma debian
1. Run apt-cache search followed by a keyword describing what you're looking for.
2. Review the short description shown next to each matching package name.
3. Use apt-cache show on a specific result to see more details before installing.
4. Narrow a long result list by searching with a more specific keyword.
Pitfalls: apt-cache search only searches cached metadata, so run apt update first if the list seems outdated.
