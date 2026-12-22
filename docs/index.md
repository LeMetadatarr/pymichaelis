# pymichaelis documentation

<!-- agent-hint
covers: the list of documentation pages
source: docs/*.md
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | sed 's|docs/||') <(grep -o '](\([a-z-]*\.md\))' docs/index.md | tr -d '()]' | sort -u)
see: ../README.md
-->

## Pages

| Page | Content |
| :--- | :--- |
| [Client](client.md) | Calls, fields, limits and errors |
| [Crawl](crawl.md) | The crawl of the headwords and the TSV file |
| [Notation](notation.md) | How `to_ipa` reads the notation |

The [README](../README.md) holds the install commands and the quickstart.

---

[Next →](client.md)
