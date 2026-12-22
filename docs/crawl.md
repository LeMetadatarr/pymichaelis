# Crawl

<!-- agent-hint
covers: the headword crawl, its files, levels, stop rules and the TSV file
source: pymichaelis/crawl.py, pymichaelis/dataset.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: client.md
-->

The site has no headword index. Its suggestions return at most five headwords for
a prefix, so the crawl walks a tree of prefixes. A reply with five headwords
means that the crawl adds one more letter. Then it fetches the page of each
headword that it found.

The commands below send requests to the site. A full crawl is long, because of
the request interval.

```bash
python -m pymichaelis.crawl --data crawl walk --dictionary espanhol --level guided --held words.txt
python -m pymichaelis.crawl --data crawl walk --dictionary espanhol --level trigram --held words.txt
python -m pymichaelis.crawl --data crawl walk --dictionary espanhol --level full
python -m pymichaelis.crawl --data crawl words --dictionary espanhol --file words.txt
python -m pymichaelis.crawl --data crawl status
python -m pymichaelis.dataset crawl/entries.jsonl michaelis.tsv
```

`words.txt` holds one word on each line. `words` looks up each word of a file
without a walk. `pymichaelis-crawl` is the same program as
`python -m pymichaelis.crawl`.

## Levels

| Level | Letters that the walk adds after a reply of five |
| :--- | :--- |
| `guided` | Letters that continue a word of the `--held` list |
| `trigram` | Letters that make a group of three letters seen in the `--held` list |
| `full` | All of `a` to `z`, the hyphen, the apostrophe and the space |

`guided` and `trigram` need `--held`. Each level uses the replies of the earlier
levels. `--max-requests` stops the walk after that number of requests.

In `walk`, the dictionaries other than `espanhol` fetch only the words that the
other dictionaries in the same directory do not hold.

## Files and a second run

| File in the `--data` directory | Content |
| :--- | :--- |
| `entries.jsonl` | One row for each page fetch, misses included: the `Entry` fields and `fetched_at` |
| `prefixes.jsonl` | One row for each suggestion reply |
| `crawl.lock` | Allows one crawl for each directory |
| `STOPPED` | The reason of a block |

A second run reads the two logs. It does not fetch a word or a prefix that a log
holds, so a finished crawl fetches nothing. To fetch again, use an empty
directory or delete the rows. In the logs, `word` is the query and `headword` is
the printed form, so use `headword` as the key.

On `Blocked`, the crawl writes `STOPPED` and exits with status 3. It does not
start while that file exists. Read the reason before you delete the file.
`SIGINT` or `SIGTERM` stops the crawl after the current request and its pauses.

## TSV file

`pymichaelis.dataset` writes the entries with the status `found` to a TSV file.
It keeps one row for each headword and homograph. When two dictionaries hold the
word, the order `espanhol`, `alemao`, `italiano`, `frances` selects the row. It
computes `ipa` again from `raw`, and the cell is empty for an unknown symbol.

The columns are `word`, `homograph`, `ipa`, `raw`, `syllables`, `pos`,
`dictionary` and `url`.

---

[← Prev](client.md) · [Home](index.md) · [Next →](notation.md)
