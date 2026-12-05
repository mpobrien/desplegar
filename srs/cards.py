"""What Claude is asked for (schema + prompt), how its output is checked, and how cards are rendered.

Card types per word:
  read : recall/recognition. Front = target-language sentence with the word in bold.
         Then lemma + monolingual definition + synonyms + contrast. Last side = native translation.
  prod : production. Front = a different sentence with ____ plus a native-language *situation*
         (the communicative intention, never a gloss). Then the full sentence with the answer bold,
         the construction, and the contrast line. Last side = native translation.
"""
import re

FIELDS = {
    "input": "the item exactly as given in the list",
    "lemma": "dictionary form (canonical form for a multi-word expression)",
    "pos": "part of speech, abbreviated in the target language",
    "skip_reason": "empty, unless the item is not valid target-language vocabulary",
    "definition": "simple monolingual definition; mark register (formal/colloquial) if relevant",
    "synonyms": "0-3 near-synonyms",
    "construction": "the usage pattern: what it governs and its typical collocations",
    "contrast_word": "the word a learner would most likely confuse it with or substitute for it ('' if none)",
    "contrast_note": "one short line, in the target language, saying how they differ ('' if none)",
    "read_sentence": "sentence A, target form in **bold**",
    "read_translation": "native translation of sentence A, the matching words in **bold**",
    "prod_situation": "native-language description of the situation/intention for sentence B",
    "prod_frame": "sentence B with exactly one ____ where the target goes",
    "prod_answer": "exact text that fills the ____",
    "prod_translation": "native translation of sentence B, the matching words in **bold**",
}

ITEM_SCHEMA = {
    "type": "object",
    "properties": {k: ({"type": "array", "items": {"type": "string"}} if k == "synonyms" else {"type": "string"})
                   for k in FIELDS},
    "required": list(FIELDS),
    "additionalProperties": False,
}
SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": ITEM_SCHEMA}},
          "required": ["items"], "additionalProperties": False}


def system_prompt(cfg):
    L, N = cfg["language"], cfg["native"]
    variety = f" Use {cfg['variety']} usage." if cfg.get("variety") else ""
    style = f"\n- {cfg['style_notes']}" if cfg.get("style_notes") else ""
    fields = "\n".join(f"  - {k}: {v}" for k, v in FIELDS.items())
    return f"""You write spaced-repetition flashcard content for a native {N} speaker learning {L} at about {cfg['level']} level.{variety}
Their goal is spontaneous, idiomatic production, so cards must train the word *in its construction and context*, not as a bare translation.

For each input item return one object with these fields:
{fields}

Rules:
- Sentence A (read) and sentence B (prod) must be two DIFFERENT, natural, everyday or professional contexts, 8-20 words each, the kind of thing a native speaker would actually say or write.
- Sentence B's context and collocations must make the target the most natural fill for the blank. Avoid frames where a common synonym fits just as well; if one can't be avoided, name it as contrast_word.
- The ____ replaces the whole target (all words of a multi-word expression), inflected as the sentence needs. prod_answer is exactly that text. No form of the target may appear elsewhere in the frame.
- prod_situation states the intention or scene ("You're telling a colleague the deadline can't move."), never a translation or definition of the target.
- The **bold** in each translation marks only the words that render the target.
- construction shows real usage, e.g. "supeditar algo a algo · estar supeditado a".
- If two items in the same batch are close in meaning, make each one's sentences fit only that item, and name the other as its contrast_word.
- If an item has a note after "|", it is the sense the learner wants; use that sense.
- If an item is ambiguous, choose the sense most useful at {cfg['level']} level.
- Keep the items in input order.{style}"""


def user_prompt(items):
    lines = [f"{i + 1}. {it['word']}" + (f" | {it['note']}" if it.get("note") else "") for i, it in enumerate(items)]
    return "Items:\n" + "\n".join(lines)


def fix_prompt(item, errors):
    return (f"Your card content for '{item.get('input')}' had problems: {'; '.join(errors)}.\n"
            f"Here it is:\n{item}\n\nReturn corrected content for this one item (an items array with one object).")


# ---- validation ---------------------------------------------------------------------------
def problems(it):
    if it.get("skip_reason"):
        return []
    e = []
    for k in ("lemma", "definition", "read_sentence", "read_translation", "prod_situation", "prod_frame",
              "prod_answer", "prod_translation"):
        if not (it.get(k) or "").strip():
            e.append(f"{k} is empty")
    if e:
        return e
    if it["prod_frame"].count("____") != 1:
        e.append("prod_frame must contain exactly one ____")
    for k in ("read_sentence", "read_translation", "prod_translation"):
        if not re.search(r"\*\*[^*]+\*\*", it[k]):
            e.append(f"{k} has no **bold** words")
    ans = it["prod_answer"].strip().lower()
    if ans and ans in it["prod_frame"].lower().replace("____", " "):
        e.append("prod_frame gives away the answer")
    filled = it["prod_frame"].replace("____", it["prod_answer"])
    if filled.replace("*", "").strip() == it["read_sentence"].replace("*", "").strip():
        e.append("read and prod sentences must be different")
    return e


# ---- rendering ----------------------------------------------------------------------------
def contrast_line(it):
    if not it.get("contrast_word"):
        return ""
    return f"≈ **{it['contrast_word']}**" + (f": {it['contrast_note']}" if it.get("contrast_note") else "")


def render_read(it, cfg):
    lab = cfg["labels"]
    mid = [f"**{it['lemma']}**" + (f" *({it['pos']})*" if it.get("pos") else ""), it["definition"]]
    if it.get("synonyms"):
        mid.append(f"*{lab['synonyms']}* " + ", ".join(it["synonyms"]))
    if it.get("contrast_word"):
        mid.append(f"*{lab['not_confuse']}* " + contrast_line(it).removeprefix("≈ "))
    return f"{it['read_sentence']}\n---\n" + "\n\n".join(mid) + f"\n---\n{it['read_translation']}"


def render_prod(it, cfg):
    lab = cfg["labels"]
    n = len(it["prod_answer"].split())
    hint = f" *({n} {lab['words']})*" if n > 1 else ""
    back = [it["prod_frame"].replace("____", f"**{it['prod_answer']}**")]
    if it.get("construction"):
        back.append(f"*{it['construction']}*")
    if it.get("contrast_word"):
        back.append(contrast_line(it))
    return (f"{it['prod_frame']}\n\n*{lab['situation']}:* {it['prod_situation']}{hint}\n---\n"
            + "\n\n".join(back) + f"\n---\n{it['prod_translation']}")


RENDER = {"read": render_read, "prod": render_prod}
