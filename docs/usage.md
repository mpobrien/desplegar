# desplegar: full usage reference

Turns a plain vocabulary list into Mochi cards that train both **recall** and **production**,
for any language.

```
lists/new.txt ──build──▶ data/<lang>/batches/<name>.json + <name>.md ──(review)──▶ push ──▶ Mochi
                 │                                                                  │
                 └── skips words already in data/<lang>/registry.json ◀─────────────┘
```

## Cards per word

| type | front | back |
|------|-------|------|
| `read` (recall) | target-language sentence, word in **bold** | lemma + pos · monolingual definition · synonyms · *don't confuse with* → native translation |
| `prod` (production) | a *different* sentence with `____` + a native-language *situation* (intention, not a gloss), word count for multi-word answers | full sentence with the answer bold · construction · contrast line → native translation |

Choose per batch with `--cards read,prod` (default), `--cards prod` (words you already recognize), or `--cards read`.

## Everyday use (Spanish)

```sh
cd ~/projects/desplegar
# 1. write a list: one item per line, optional sense after "|"
#      banco | bench
#      echar en cara
python3 srs.py build es lists/my-words.txt            # → data/es/batches/<date>-my-words.md
# 2. read the .md preview. Regenerate anything you don't like:
python3 srs.py redo data/es/batches/<batch>.json cundir --note "to spread (panic)"
#    (or hand-edit the .json, then: python3 srs.py preview <batch>.json)
# 3. send to Mochi (MOCHI_API_KEY env var, or you're prompted)
python3 srs.py push data/es/batches/<batch>.json --limit 2   # check two cards first
python3 srs.py push data/es/batches/<batch>.json
```

Options: `--deck "C1 vocabulario"` (default from `langs/es.json`), `--force` (include words already
known), `--name` (batch name). `build <batch>.json` resumes an interrupted or partly failed run;
`push` is resumable too.

## A new language

```sh
python3 srs.py init it --name Italian --level B2 --deck "italiano"   # Claude translates the card labels
#   edit langs/it.json if you like (variety, style_notes, default_deck, cards)
python3 srs.py known it lists/italian-words-i-already-have.txt      # optional
python3 srs.py sync it --decks "italiano"                           # optional: read headwords from Mochi
python3 srs.py build it lists/italian-a.txt
```

## Generation backend

`backend` in `langs/<lang>.json`:
- `auto` (default): the Anthropic API if `ANTHROPIC_API_KEY` is set and `pip install anthropic` is done, else Claude Code.
- `claude`: the Claude Code CLI (`claude -p --json-schema`), uses your Claude login.
- `api`: Anthropic SDK, model `claude-opus-5-5`.

`model` overrides the default (`opus` for the CLI, `claude-opus-5-5` for the API). `batch_size` words go
in each request, and `workers` requests run in parallel.

Every generated item is checked: exactly one `____`, the answer isn't already in the frame, bold present
in sentence and translations, the two sentences differ. Failures get one automatic repair request.
Anything still failing is listed at the top of the preview and is not pushed.

## Files

- `srs.py`: the CLI
- `srs/cards.py`: prompt, schema, checks, card rendering (edit this to change card design)
- `srs/llm.py`, `srs/mochi.py`, `srs/config.py`
- `langs/<code>.json`: per-language settings and labels
- `data/<code>/registry.json`: every word that already has cards (Spanish is seeded with 3,049 from the earlier conversion)
- `data/<code>/batches/`: one JSON + one Markdown preview per list
- `legacy/`: the one-off 2026-12 conversion scripts and data

## Refreshing memorized cards

```sh
python3 srs.py refresh es [--min-interval 21] [--all] [--decks "A,B"] [--limit N]
python3 srs.py refresh data/es/refresh/<date>.json      # resume / retry failures
python3 srs.py refresh-push data/es/refresh/<date>.json [--limit N] [--dry-run]
```

Selects reading, cloze and productive cards whose last review gave an interval of at least `--min-interval` days
(`--all`: any reviewed card), skipping decks in `exclude_decks` and cards already refreshed but not reviewed since.
Claude writes one new sentence per card in the same sense, avoiding the settings of every earlier sentence
(kept in `data/<lang>/refresh_log.json`). Discrimination cards are left alone. Template cards get their fields updated too.
