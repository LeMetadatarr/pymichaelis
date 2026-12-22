# Client

<!-- agent-hint
covers: Client, the four dictionaries, the Entry fields, limits and errors
source: pymichaelis/client.py, pymichaelis/models.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: crawl.md, notation.md
-->

No key is necessary. The examples on this page run against made-up responses in
the checker. Install the package as the [README](../README.md#install) shows.

## Dictionaries

`DICTIONARIES` holds four halves of the Dicionário Escolar: `espanhol`, `alemao`,
`italiano` and `frances`. The library does not read the Portuguese-to-English
dictionary, which has no transcription. It does not read definitions or
translations, and it has no list of headwords except the one that the
[crawl](crawl.md) builds.

## Look up a word

```python
from pymichaelis import DICTIONARIES, Client

client = Client()
spanish = DICTIONARIES["espanhol"]
noun = client.lookup(spanish, "colher")
print(noun.headword, noun.homograph, noun.ipa)
link = next(link for link in noun.related if link.homograph == 2)
verb = client.follow(spanish, link)
print(verb.headword, verb.homograph, verb.ipa)
```

```text
colher 1 koˈʎɛɾ
colher 2 koˈʎeɾ
```

`lookup` returns the first homograph only. The others are in `related`, the
"Veja também" links, and `follow` fetches one of them.

The site ignores accents, so `cafe` returns `café`. For a missing word the site
can return a longer headword, for example `flagelação` for `flag`. Check
`matches_query` before you use an entry for the word that you asked for.

## Fields

`lookup` and `follow` return an `Entry`.

| Field | Meaning |
| :--- | :--- |
| `word` | The query |
| `dictionary`, `url` | Dictionary name and page address |
| `status` | `found`, `no_entry` or `no_transcription` |
| `headword` | Printed headword. More than one form is joined with `, `, as in `a, A` |
| `homograph` | Homograph number, or `None` |
| `syllables` | Syllable division, or `None` |
| `raw` | First transcription as served, or `None` |
| `raw_more` | Other transcriptions of the page |
| `ipa` | IPA form of `raw`. `None` when there is no `raw`, or a symbol is not in the key |
| `pos` | Grammatical classes |
| `related` | `Link` objects with `text`, `homograph` and `path` |
| `matches_query` | A property: a form of the headword equals the query, without regard to accents and case |

`to_dict()` gives the fields as a dictionary. It does not include `matches_query`.

## Suggestions

```python
from pymichaelis import DICTIONARIES, Client

print(Client().suggest(DICTIONARIES["espanhol"], "pess"))
```

```text
('pessoal', 'pessoa', 'péssimo', 'pessimista', 'pêssego')
```

The site returns at most five headwords for a prefix. A reply with fewer than
five is the full list for that prefix.

## No entry and errors

A missing word gives an `Entry` with the status `no_entry`, or an entry for a
longer headword. A server problem never gives `no_entry`.

```python
from pymichaelis import DICTIONARIES, Client

entry = Client().lookup(DICTIONARIES["espanhol"], "xqzwv")
print(entry.status, entry.headword, entry.matches_query)
```

```text
no_entry None False
```

`Client` raises `Blocked`, a `RuntimeError`, in these cases. Read the message and
stop. Do not try to get past a block.

| Case | What the client does first |
| :--- | :--- |
| A redirect | Nothing |
| A 403 or 429 status, twice within 100 requests | Pauses 120 seconds after the first one, or the `Retry-After` seconds if more |
| A 5xx status or a network error that continues | Pauses 30, 60, 120, 240, 480 and 900 seconds between tries, 30 minutes in total |
| Another status that is not 200. A 404 with the page "Verbete não encontrado" gives `no_entry` | Nothing |
| A cut page, or a page or suggestion reply that the parser does not know | Nothing |

Each pause prints a line. `to_ipa` raises `UnknownSymbol`, a `ValueError`.

## Limits, session, proxy and timeout

A `Client` sends one request at a time, and starts at most one each 1.05 seconds
(`min_interval`). Do not set a shorter interval, and use one `Client` at a time.

Each request has a timeout of 30 seconds. There is no parameter to change it.

`Client(session=...)` accepts a `requests.Session`. The client sets the
`User-Agent` header of that session to `pymichaelis/0.1` and limits its HTTPS
connections to one. For a proxy, set `session.proxies` or the `HTTPS_PROXY`
variable.

The other parameters are `server_error_backoff` (the pauses), `refusal_pause` and
`refusal_window`. `requests_sent` counts the requests.

---

[← Prev](index.md) · [Home](index.md) · [Next →](crawl.md)
