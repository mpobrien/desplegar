# desplegar

Generates Mochi flashcards from vocabulary lists, with Claude writing the content. Configured for Spanish (C1); other languages via `langs/<code>.json`.

## Cards

Each word gets up to two cards:

- **read**: sentence with the word in bold → lemma, definition, synonyms, contrast with similar words → English translation.
- **prod**: an English situation plus a different sentence with a gap → the answer with its construction (e.g. *disponer de algo*) → English translation.

Words you only need to recognize get just the read card. Mochi handles scheduling.

## Rationale

- The main card is productive because practice transfers mostly to the same kind of retrieval (Yanagisawa 2016; Nakata 2016).
- Fronts are sentences rather than bare words, and mature cards get new sentences, so you learn the word, not the prompt.
- Constructions and contrast lines are included because those are the usual source of errors in production.
- Card performance doesn't show whether you can use a word. Production sprints (below) check that separately.

## Usage

Requires `MOCHI_API_KEY` (or enter it when prompted) and either Claude Code or `ANTHROPIC_API_KEY`.

Add words:

```sh
python3 srs.py build es lists/my-words.txt   # writes data/es/batches/<batch>.json + .md preview
python3 srs.py redo <batch>.json <word>      # regenerate one word
python3 srs.py push <batch>.json             # create the cards in Mochi
```

`--cards prod` creates only productive cards.

Weekly, give memorized cards a new sentence (same word, same sense, unfamiliar context):

```sh
python3 srs.py refresh es                    # cards with an interval of 21+ days → data/es/refresh/<date>.md preview
python3 srs.py refresh-push data/es/refresh/<date>.json
```

Only the sentence, its translation and (on productive cards) the situation change; review history is kept. A card isn't refreshed again until you've reviewed the new sentence. `--min-interval N`, `--all`, `--decks "A,B"` and `--limit N` adjust the selection.

Every week or two, run a production sprint:
1. Ask Claude for a sprint on recent words.
2. Write responses without the cards.
3. Get corrections.
4. Turn errors into new cards.

See `legacy/sprint_01.md` for an example sprint.

## Files

- `srs.py`, `srs/`: CLI. The card format and prompts are in `srs/cards.py`.
- `langs/`: per-language settings.
- `data/<code>/registry.json`: words that already have cards. These are skipped on build.
- `docs/usage.md`: full command reference.
- `legacy/`: one-off scripts from converting the original ~2,800 cards.
