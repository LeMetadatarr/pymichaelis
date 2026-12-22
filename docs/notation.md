# Notation

<!-- agent-hint
covers: to_ipa and the symbol table
source: pymichaelis/notation.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: client.md
-->

```python
from pymichaelis import to_ipa

print(to_ipa("[pes′oә]"))
```

```text
peˈsoə
```

`to_ipa` follows the publisher's key at
<https://michaelis.uol.com.br/escolar-espanhol/transcricao-fonetica-do-portugues/>.

| Michaelis | IPA | What the key says |
|---|---|---|
| `′` before the vowel | `ˈ` before the syllable | The stress mark precedes the stressed vowel, as in `[f′ɛ]`. |
| `r` | `ɾ` | "para r brando: arma [′arma], achar [aʃ′ar]" |
| `r̄` | `ʁ` | "para r forte e aspirado, inicial ou rr: rato [r̄′atu], correr [kor̄′er]" |
| `ә` (U+04D9) | `ə` | The key prints U+0259: "mesa [m′esə]". Entries serve the Cyrillic letter. |
| `ʌ` | `ɐ` | "cama [k′ʌma], cana [k′ʌna]" |
| `λ` | `ʎ` | "para lh: lhama [λ′ãmə], calha [k′aλə]" |
| `ñ` | `ɲ` | "para nh: linho [l′iñu]" |
| `g` | `ɡ` | "gato [g′atu]" |

Some entries print the spelling letter ⟨c⟩ in place of a symbol, as in
`[t′ocu]` for toco. `to_ipa` reads it by its spelling value: `s` before `e`, `ɛ`,
`i`, `ĩ`, `ẽ` or `j`, and `k` elsewhere. A stress mark between the ⟨c⟩ and the
next sound does not count.

Every other symbol of the key is already IPA. `to_ipa` raises `UnknownSymbol` on
a symbol outside the key, and the crawl then stores `ipa` as null beside the raw
text.

The key defines `ʌ` by example only, so the `ɐ` is a reading of the key. The key
also calls `r̄` "aspirado", and `ʁ` is the symbol that orthography2ipa writes for
this rhotic. The raw text stays in every row, so a consumer can read these two
symbols differently.

The transcriptions are a teaching norm: they have no [tʃ] or [dʒ] and no
regional coda. Use them for stress and mid vowel quality, not for allophones.

---

[← Prev](crawl.md) · [Home](index.md)
