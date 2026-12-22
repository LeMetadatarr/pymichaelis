# pymichaelis

## Map

| Path | Content |
| :--- | :--- |
| `pymichaelis/client.py` | HTTP client, page parser, `Blocked` |
| `pymichaelis/models.py` | `Entry`, `Link`, `Dictionary` |
| `pymichaelis/notation.py` | `to_ipa` |
| `pymichaelis/crawl.py` | Resumable crawl |
| `pymichaelis/dataset.py` | TSV file from the crawl log |
| `tests/` | Offline tests with saved pages |
| `docs/` | Documentation, start at `docs/index.md` |

## Commands

```bash
uv venv .venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest
```

## Rules

- Keep `raw` as served. Change `ipa` only through `pymichaelis/notation.py`.
- `Blocked` is final: add no retry, proxy or archive route around it.
- Keep the request interval at 1.05 seconds or more.
- Tests use no network.
- Examples in the documentation run on `docs/fixtures/responses.json`.
