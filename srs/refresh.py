"""Refresh: replace the example sentence on cards you've probably memorized.

A card is a candidate when its last review gave it an interval >= min_interval days and it hasn't been
refreshed since that review. Claude writes a new sentence for the same word *in the same sense*, in a
different setting from every sentence the card has had before. Only the sentence parts change (front,
the filled sentence on a productive card's back, and the translation); definitions, synonyms,
constructions and contrast lines stay as they are. Updating in place keeps the review history.
"""
import datetime, re

# ---- reading card structure ------------------------------------------------------------------
def when(v):
    if isinstance(v, dict):
        v = v.get("date")
    if not isinstance(v, str):
        return None
    try:
        d = datetime.datetime.fromisoformat(v.replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def last_interval(card):
    """(date of last review, days until it was next due) or (None, None)."""
    revs = card.get("reviews") or []
    if not revs:
        return None, None
    r = revs[-1]
    d, due = when(r.get("date")), when(r.get("due"))
    if not d or not due:
        return d, None
    return d, (due - d).days


def parse(card, cfg):
    """Classify a card and pull out its sentence parts. Returns dict or None if it isn't one we refresh."""
    ct = card.get("content") or ""
    sides = ct.split("\n---\n")
    if len(sides) < 2:
        return None
    s0 = sides[0].strip()
    lab = cfg["labels"]["situation"]
    trans = sides[-1].strip() if len(sides) >= 3 else ""
    if s0.startswith("¿**"):
        return None                                   # discrimination card: two sentences, left alone
    m = re.match(rf"\*{re.escape(lab)}:\*\s*(.+?)\n\n(.+)$", s0, re.S)
    if m and "____" in m.group(2):                    # productive, situation first (2026-12 conversion)
        return dict(kind="prod", style="sit_first", situation=m.group(1).strip(), sentence=m.group(2).strip(),
                    meaning=sides[1].strip(), translation=trans, sides=sides)
    m = re.match(rf"(.+?)\n\n\*{re.escape(lab)}:\*\s*(.+?)(\s*\*\(\d+ [^)]*\)\*)?$", s0, re.S)
    if m and "____" in m.group(1):                    # productive, frame first (srs.py build)
        return dict(kind="prod", style="frame_first", situation=m.group(2).strip(), sentence=m.group(1).strip(),
                    meaning=sides[1].strip(), translation=trans, sides=sides)
    if "{{" in s0:                                    # cloze; keep its hint line
        m = re.match(r"(.+?)(\n\n\*\(.*\)\*)?$", s0, re.S)
        return dict(kind="cloze", sentence=m.group(1).strip(), hint=(m.group(2) or "").strip(),
                    meaning=m.group(2) or "", translation=sides[-1].strip() if len(sides) >= 2 else "", sides=sides)
    if re.search(r"\*\*[^*]+\*\*", s0):               # reading card
        return dict(kind="read", sentence=s0, meaning=sides[1].strip() if len(sides) >= 3 else "",
                    translation=trans, sides=sides)
    return None


# ---- what Claude is asked -----------------------------------------------------------------------
ITEM = {"type": "object", "properties": {
    "id": {"type": "string"},
    "sentence": {"type": "string", "description": "the new sentence in the card's format"},
    "answer": {"type": "string", "description": "prod only: exact text that fills the ____ ('' otherwise)"},
    "situation": {"type": "string", "description": "prod only: native-language intention/scene ('' otherwise)"},
    "translation": {"type": "string", "description": "native translation of the new sentence, the words rendering the target in **bold**"},
}, "required": ["id", "sentence", "answer", "situation", "translation"], "additionalProperties": False}
SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": ITEM}},
          "required": ["items"], "additionalProperties": False}


def system_prompt(cfg):
    L, N = cfg["language"], cfg["native"]
    variety = f" Use {cfg['variety']} usage." if cfg.get("variety") else ""
    style = f"\n- {cfg['style_notes']}" if cfg.get("style_notes") else ""
    return f"""You refresh flashcards for a native {N} speaker learning {L} at about {cfg['level']} level.{variety}
The learner has started to recognise these cards by their sentence instead of by the word. For each card, write ONE new sentence that tests the same word in an unfamiliar context.

Rules:
- Same target word, SAME sense. The card's back (definition, answer, construction) and its current translation show which sense; keep it, and keep the construction shown if there is one.
- Make it unfamiliar: a different topic, setting and subject from the current sentence and every previous one listed, and little shared vocabulary. Vary tense, person or form of the target where natural.
- Natural, 8-20 words, something a native speaker would actually say or write.
- Format by card type:
  - read: the target form in **bold**.
  - cloze: the target form inside {{{{double braces}}}}, exactly once. The existing hint line stays, so the sentence must still suit it.
  - prod: exactly one ____ where the target goes; `answer` is exactly the text that fills it; no form of the target elsewhere in the sentence; the context must make the target the most natural fill (not a common synonym). `situation` is a short {N} description of the intention or scene, never a translation or definition of the target.
- `translation`: a natural {N} translation; **bold** only the words that render the target.
- Return one item per card, with the card's id.{style}"""


def user_prompt(jobs):
    out = []
    for j in jobs:
        p = j["parsed"]
        lines = [f"### id={j['id']}  type={p['kind']}", f"current sentence: {p['sentence']}"]
        if p.get("situation"):
            lines.append(f"current situation: {p['situation']}")
        if p.get("meaning"):
            lines.append("card back:\n" + p["meaning"])
        if p.get("translation"):
            lines.append(f"current translation: {p['translation']}")
        if j.get("previous"):
            lines.append("previous sentences (avoid these settings too): " + " | ".join(j["previous"]))
        out.append("\n".join(lines))
    return "Cards:\n\n" + "\n\n".join(out)


def fix_prompt(job, item, errors):
    return (user_prompt([job]) + f"\n\nYour previous answer for this card had problems: {'; '.join(errors)}.\n"
            f"It was: {item}\nReturn a corrected item (an items array with one object).")


# ---- checks + rendering ----------------------------------------------------------------------
def _plain(s):
    return re.sub(r"[*{}_]", "", s).strip().lower()


def problems(job, it):
    p, e = job["parsed"], []
    s = (it.get("sentence") or "").strip()
    if not s:
        return ["sentence is empty"]
    if p["kind"] == "read" and not re.search(r"\*\*[^*]+\*\*", s):
        e.append("sentence has no **bold** target")
    if p["kind"] == "cloze" and len(re.findall(r"\{\{.+?\}\}", s)) != 1:
        e.append("sentence must contain exactly one {{...}}")
    if p["kind"] == "prod":
        ans = (it.get("answer") or "").strip()
        if s.count("____") != 1:
            e.append("sentence must contain exactly one ____")
        if not ans:
            e.append("answer is empty")
        elif ans.lower() in s.lower().replace("____", " "):
            e.append("sentence gives away the answer")
        if not (it.get("situation") or "").strip():
            e.append("situation is empty")
    if p.get("translation") and not re.search(r"\*\*[^*]+\*\*", it.get("translation") or ""):
        e.append("translation has no **bold** words")
    old = [p["sentence"]] + list(job.get("previous") or [])
    if _plain(s) in {_plain(o) for o in old}:
        e.append("sentence is not new")
    return e


def render(job, it, cfg):
    """New content (and new template fields, if the card uses them)."""
    p, lab = job["parsed"], cfg["labels"]
    sides = list(p["sides"])
    s = it["sentence"].strip()
    if p["kind"] == "read":
        sides[0] = s
    elif p["kind"] == "cloze":
        sides[0] = s + (f"\n\n{p['hint']}" if p.get("hint") else "")
    else:
        ans, sit = it["answer"].strip(), it["situation"].strip()
        if p["style"] == "sit_first":
            sides[0] = f"*{lab['situation']}:* {sit}\n\n{s}"
        else:
            n = len(ans.split())
            hint = f" *({n} {lab['words']})*" if n > 1 else ""
            sides[0] = f"{s}\n\n*{lab['situation']}:* {sit}{hint}"
        back = sides[1].split("\n\n")
        back[0] = s.replace("____", f"**{ans}**")
        sides[1] = "\n\n".join(back)
    if p.get("translation") and len(sides) >= (3 if p["kind"] != "cloze" else 2):
        sides[-1] = it["translation"].strip()
    content = "\n---\n".join(sides)
    body = {"content": content}
    f = job.get("fields")
    if f and "name" in f and len(f) == 2:             # two-field template (name = front, other = rest)
        other = next(k for k in f if k != "name")
        body["fields"] = {"name": {"id": "name", "value": sides[0]},
                          other: {"id": other, "value": "\n\n---\n\n".join(sides[1:])}}
        if job.get("template_id"):
            body["template-id"] = job["template_id"]
    return body
