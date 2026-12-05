# desplegar

*desplegar* (Spanish): to unfold, to deploy. You take vocabulary you already recognise and put it to **use**.

desplegar turns vocabulary lists into [Mochi](https://mochi.cards) flashcards. Claude writes the card content. It works for any language and is currently set up for Spanish at C1.

## Why it works this way

The goal is to use words spontaneously in speech and writing, not to score well on flashcards. Each design choice follows from that:

| Choice | Reason |
|---|---|
| **The default card is productive.** It shows a situation and a sentence with a gap, and you produce the word. | Practice transfers to the kind of task you practise. Recall a word's meaning and you get better at recalling meanings; produce the word and you get better at producing it (Yanagisawa 2016; Nakata 2016). |
| **Every card front is a sentence, never a bare word.** | Bare-word cards give a false sense of knowing a word. |
| **Each card rotates through several sentences once it matures.** | Without rotation you end up memorising the prompt instead of the word. |
| **Words are learned with their construction**, e.g. *disponer de algo*, *proveer a alguien de algo*. | Knowing the construction is what makes speech sound idiomatic, not just correct. |
| **Near-synonyms get a "no confundir con" line**, or a card that makes you choose between the two. | Similar words blur together unless you are made to tell them apart. |
| **Reading-only words get only a recognition card.** | Literary words such as *sotana* or *gozne* aren't worth the review time it takes to learn to produce them. |
| **Mochi does the spacing.** | Spaced practice works, and longer gaps help long-term retention (Kim & Webb 2022). |
| **Production sprints happen outside the cards.** | Getting a card right doesn't prove you can use the word. |

The weakest link is the last step. There is little evidence that flashcard performance turns into fluent speech, which is why the sprints exist: they test that step directly.

**Levels of knowing a word:**
1. Recognise it.
2. Recall its meaning.
3. Produce it on a card.
4. Use it correctly in a new sentence, which the sprints check.
5. Use it deliberately in conversation.
6. Use it without thinking about it.

Cards cover levels 1–3. Everything above that has to come from real writing and speaking.

## How to use it

**Setup.**
- Set the `MOCHI_API_KEY` environment variable, or paste the key when prompted.
- Content is generated through Claude Code, or through the Anthropic API if `ANTHROPIC_API_KEY` is set.

**1. Add new words.** Do this whenever you collect some.

```sh
python3 srs.py build es lists/my-words.txt     # write the cards → data/es/batches/<batch>.md preview
python3 srs.py redo <batch>.json cundir        # regenerate any card you don't like
python3 srs.py push <batch>.json               # send to Mochi
```

Each word gets a reading card and a productive card. Add `--cards prod` for words you already recognise. One item per line in the list; you can add a sense after `|`, e.g. `banco | bench`.

**2. Rotate contexts.** Do this weekly.

```sh
python3 legacy/mochi_tool.py rotate legacy/prod.json
```

This puts a fresh sentence on any card whose review interval has reached 3 weeks. Your review history is kept.

**3. Run a production sprint.** Do this every week or two.
1. Ask Claude for a sprint on your recent words. You get four scenarios with five target words each.
2. Write or speak your answers without looking at the cards, and paste them back.
3. Claude corrects meaning, grammar, collocation and register.
4. Your mistakes become new or edited cards.

Example: `legacy/sprint_01.md`.

## Files

- `srs.py`, `srs/`: the CLI. `srs/cards.py` holds the card design and the prompts.
- `langs/<code>.json`: per-language settings and card labels.
- `data/<code>/registry.json`: every word that already has cards, so nothing gets duplicated.
- `docs/usage.md`: all commands and options, including how to add a new language.
- `legacy/`: the one-off December 2026 conversion of about 2,800 existing cards (triage, release and rotation).
