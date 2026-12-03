title: Read JSON in the shell
keywords: jq, json terminal, json ayrıştır
1. jq '.field' file.json; jq -r for raw strings; jq '.[] | .name' for lists.
Pitfalls: parsing JSON with grep.
