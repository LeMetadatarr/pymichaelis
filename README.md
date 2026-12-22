# pymichaelis

pymichaelis reads the phonetic transcriptions of Brazilian Portuguese from the
Portuguese-to-foreign halves of the Michaelis Dicionário Escolar. It keeps each
transcription as the site serves it, and it adds an IPA form beside it.

You are responsible for the terms of [Michaelis](https://michaelis.uol.com.br/).

## Install

The package is not on PyPI. It needs Python 3.11 or later.

```bash
git clone https://github.com/LeMetadatarr/pymichaelis
cd pymichaelis
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e .
```

## Quickstart

```python
from pymichaelis import DICTIONARIES, Client

client = Client()
entry = client.lookup(DICTIONARIES["espanhol"], "pessoa")
print(entry.status, entry.headword, entry.raw, entry.ipa, entry.pos)
```

```text
found pessoa [pes′oә] peˈsoə ('sf',)
```

## Documentation

| Page | Content |
| :--- | :--- |
| [Index](docs/index.md) | All pages |
| [Client](docs/client.md) | Calls, fields, limits and errors |
| [Crawl](docs/crawl.md) | The crawl of the headwords and the TSV file |
| [Notation](docs/notation.md) | How `to_ipa` reads the notation |

## Licence

Apache-2.0.
