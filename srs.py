#!/usr/bin/env python3
"""desplegar: vocab list -> reviewed card content -> Mochi.

  python3 srs.py init LANG --name Italian [--native English] [--deck "italiano"]
                                              create langs/LANG.json (labels translated by Claude)
  python3 srs.py build LANG LIST.txt [--deck D] [--cards read,prod] [--name N] [--force]
                                              generate content for new words -> data/LANG/batches/N.json + N.md
  python3 srs.py build BATCH.json             resume: generate whatever is still pending / failed
  python3 srs.py redo BATCH.json WORD [WORD...] [--note "sense"]
                                              regenerate specific words after reviewing N.md
  python3 srs.py preview BATCH.json           rewrite the N.md preview (e.g. after hand-editing the JSON)
  python3 srs.py push BATCH.json [--limit N] [--dry-run]
                                              create the cards in Mochi (resumable); adds words to the registry
  python3 srs.py known LANG FILE              add words you already have cards for to the registry
  python3 srs.py sync LANG [--decks "A,B"]    add headwords found on existing Mochi cards to the registry
  python3 srs.py status LANG                  list batches and their progress

List format: one item per line; optional sense note after "|" (e.g. "banco | bench"); "#" starts a comment.
"""
import argparse, concurrent.futures as cf, datetime, json, os, re, sys, threading

from srs import cards, config, llm

lock = threading.Lock()


# ---- helpers ------------------------------------------------------------------------------
def read_list(path):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        word, _, note = (line.replace("\t", "|")).partition("|")
        out.append({"word": word.strip(), "note": note.strip()})
    return out


def load_batch(path):
    b = json.load(open(path))
    return b, config.load(b["lang"])


def save_batch(path, b):
    with lock:
        config.write_json(path, b)


def batches(code):
    d = os.path.join(config.data_dir(code), "batches")
    return sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".json"))


def in_other_batches(code, cfg, exclude):
    seen = {}
    for p in batches(code):
        if os.path.abspath(p) == os.path.abspath(exclude):
            continue
        for it in json.load(open(p))["items"]:
            if it["status"] in ("ok", "pending", "error"):
                seen[config.norm(it["word"], cfg)] = os.path.basename(p)
    return seen


# ---- generation ---------------------------------------------------------------------------
def generate_chunk(chunk, cfg):
    sysp = cards.system_prompt(cfg)
    try:
        out = llm.generate(sysp, cards.user_prompt(chunk), cards.SCHEMA, cfg["backend"], cfg["model"])["items"]
    except (llm.LLMError, KeyError, json.JSONDecodeError) as e:
        for it in chunk:
            it.update(status="error", errors=[f"generation failed: {e}"])
        return
    by_input = {config.norm(o.get("input", ""), cfg): o for o in out}
    for i, it in enumerate(chunk):
        o = by_input.get(config.norm(it["word"], cfg)) or (out[i] if len(out) == len(chunk) else None)
        if o is None:
            it.update(status="error", errors=["missing from Claude's answer"]); continue
        errs = cards.problems(o)
        if errs:  # one repair attempt
            try:
                fixed = llm.generate(sysp, cards.fix_prompt(o, errs), cards.SCHEMA, cfg["backend"], cfg["model"])["items"]
                if fixed and not cards.problems(fixed[0]):
                    o, errs = fixed[0], []
            except (llm.LLMError, KeyError, json.JSONDecodeError):
                pass
        if o.get("skip_reason"):
            it.update(status="skipped", data=o, errors=[o["skip_reason"]])
        else:
            it.update(status="error" if errs else "ok", data=o, errors=errs)


def run_generation(path, b, cfg):
    todo = [it for it in b["items"] if it["status"] in ("pending", "error")]
    if not todo:
        print("nothing to generate"); return
    size, workers = cfg["batch_size"], cfg["workers"]
    chunks = [todo[i:i + size] for i in range(0, len(todo), size)]
    print(f"generating {len(todo)} word(s) in {len(chunks)} request(s) via {llm.pick_backend(cfg['backend'])}...")
    done = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for fut in cf.as_completed([ex.submit(generate_chunk, c, cfg) for c in chunks]):
            fut.result()
            done += 1
            save_batch(path, b)
            print(f"  {done}/{len(chunks)} requests done")
    write_preview(path, b, cfg)
    summary(b, path)


def summary(b, path):
    c = {}
    for it in b["items"]:
        c[it["status"]] = c.get(it["status"], 0) + 1
    print(f"{os.path.basename(path)}: " + ", ".join(f"{v} {k}" for k, v in sorted(c.items())))
    print(f"review: {path[:-5]}.md")


# ---- preview ------------------------------------------------------------------------------
def write_preview(path, b, cfg):
    out = [f"# {os.path.basename(path)[:-5]}", "",
           f"Deck: **{b['deck']}** · cards per word: {', '.join(b['cards'])}", ""]
    bad = [it for it in b["items"] if it["status"] in ("error", "skipped", "known", "duplicate")]
    if bad:
        out += ["## Not included", ""]
        out += [f"- **{it['word']}**: {it['status']} - {'; '.join(it.get('errors') or [])}" for it in bad]
        out.append("")
    out += ["## Cards", ""]
    for it in b["items"]:
        if it["status"] != "ok":
            continue
        d = it["data"]
        out.append(f"### {d['lemma']}" + (f"  ·  _{it['note']}_" if it.get("note") else ""))
        for t in b["cards"]:
            out += [f"**{t}**", "", "```", cards.RENDER[t](d, cfg), "```", ""]
    with open(path[:-5] + ".md", "w") as f:
        f.write("\n".join(out))


# ---- commands -----------------------------------------------------------------------------
def cmd_init(a):
    p = config.lang_path(a.lang)
    if os.path.exists(p):
        raise SystemExit(f"{p} already exists")
    labels = llm.generate(
        "You translate short UI labels for flashcards.",
        f"Translate these flashcard labels into {a.name}. Keep them short; 'synonyms' should be an abbreviation "
        f"like 'Syn.'. Return JSON.\nsituation: Situation\nsynonyms: Syn.\nnot_confuse: Don't confuse with\n"
        f"words: words\nalso give 'articles': the {a.name} definite/indefinite articles in lowercase (empty if none).",
        {"type": "object", "additionalProperties": False,
         "required": ["situation", "synonyms", "not_confuse", "words", "articles"],
         "properties": {k: {"type": "string"} for k in ("situation", "synonyms", "not_confuse", "words")}
         | {"articles": {"type": "array", "items": {"type": "string"}}}})
    arts = labels.pop("articles")
    cfg = {"language": a.name, "native": a.native, "level": a.level, "variety": a.variety or "",
           "style_notes": "", "default_deck": a.deck or f"{a.name} vocab", "cards": ["read", "prod"],
           "labels": labels, "articles": arts, "backend": "auto", "model": None, "batch_size": 12, "workers": 3}
    os.makedirs(os.path.dirname(p), exist_ok=True)
    config.write_json(p, cfg)
    config.data_dir(a.lang)
    print(f"wrote {p} - check the labels, then: python3 srs.py build {a.lang} words.txt")


def cmd_build(a):
    if a.target.endswith(".json"):  # resume
        b, cfg = load_batch(a.target)
        return run_generation(a.target, b, cfg)
    if not a.list:
        raise SystemExit("usage: srs.py build LANG LIST.txt")
    cfg = config.load(a.target)
    name = a.name or f"{datetime.date.today().isoformat()}-{os.path.splitext(os.path.basename(a.list))[0]}"
    path = os.path.join(config.data_dir(a.target), "batches", f"{name}.json")
    if os.path.exists(path):
        raise SystemExit(f"{path} exists - resume it with: python3 srs.py build {path}")
    reg = config.load_registry(a.target)
    other = in_other_batches(a.target, cfg, path)
    items, seen = [], set()
    for it in read_list(a.list):
        k = config.norm(it["word"], cfg)
        st, why = "pending", []
        if k in seen:
            st, why = "duplicate", ["listed twice"]
        elif not a.force and k in reg:
            st, why = "known", [f"already has cards ({reg[k]['source']})"]
        elif not a.force and k in other:
            st, why = "known", [f"already in batch {other[k]}"]
        seen.add(k)
        items.append({**it, "status": st, "errors": why, "data": None, "pushed": {}})
    b = {"lang": a.target, "deck": a.deck or cfg["default_deck"], "cards": (a.cards or ",".join(cfg["cards"])).split(","),
         "source": os.path.abspath(a.list), "created": datetime.datetime.now().isoformat(timespec="seconds"),
         "items": items}
    for t in b["cards"]:
        if t not in cards.RENDER:
            raise SystemExit(f"unknown card type '{t}' (use: {', '.join(cards.RENDER)})")
    skipped = [it["word"] for it in items if it["status"] != "pending"]
    if skipped:
        print(f"skipping {len(skipped)} already known / duplicate: {', '.join(skipped[:15])}{' ...' if len(skipped) > 15 else ''}"
              "  (use --force to include)")
    save_batch(path, b)
    run_generation(path, b, cfg)


def cmd_redo(a):
    b, cfg = load_batch(a.batch)
    want = {config.norm(w, cfg) for w in a.words}
    hit = 0
    for it in b["items"]:
        keys = {config.norm(it["word"], cfg)} | ({config.norm(it["data"]["lemma"], cfg)} if it.get("data") else set())
        if keys & want:
            if it.get("pushed"):
                print(f"  note: {it['word']} was already pushed; new cards will be added, the old ones stay")
            it.update(status="pending", data=None, errors=[], pushed={})
            if a.note is not None:
                it["note"] = a.note
            hit += 1
    if not hit:
        raise SystemExit("none of those words are in this batch")
    save_batch(a.batch, b)
    run_generation(a.batch, b, cfg)


def cmd_preview(a):
    b, cfg = load_batch(a.batch)
    for it in b["items"]:  # re-check hand edits
        if it.get("data") and it["status"] in ("ok", "error"):
            it["errors"] = cards.problems(it["data"])
            it["status"] = "error" if it["errors"] else "ok"
    save_batch(a.batch, b)
    write_preview(a.batch, b, cfg)
    summary(b, a.batch)


def cmd_push(a):
    from srs import mochi
    b, cfg = load_batch(a.batch)
    jobs = [(it, t) for it in b["items"] if it["status"] == "ok" for t in b["cards"] if t not in it["pushed"]]
    if a.limit:
        jobs = jobs[:a.limit]
    errs = [it["word"] for it in b["items"] if it["status"] == "error"]
    if errs:
        print(f"not pushing {len(errs)} word(s) with errors: {', '.join(errs)}  (fix with redo, or edit + preview)")
    print(f"{len(jobs)} card(s) to create in deck '{b['deck']}'")
    if a.dry_run:
        for it, t in jobs[:3]:
            print(f"\n--- {it['data']['lemma']} [{t}] ---\n{cards.RENDER[t](it['data'], cfg)}")
        return
    for n, (it, t) in enumerate(jobs, 1):
        it["pushed"][t] = mochi.create_card(b["deck"], cards.RENDER[t](it["data"], cfg))
        save_batch(a.batch, b)
        if n % 25 == 0:
            print(f"  {n}/{len(jobs)}")
    done = [it for it in b["items"] if it["status"] == "ok" and all(t in it["pushed"] for t in b["cards"])]
    config.add_to_registry(b["lang"], cfg, [it["data"]["lemma"] for it in done] + [it["word"] for it in done],
                           os.path.basename(a.batch))
    print(f"done. {len(done)} word(s) fully in Mochi.")


def cmd_known(a):
    cfg = config.load(a.lang)
    words = [it["word"] for it in read_list(a.file)]
    before = len(config.load_registry(a.lang))
    config.add_to_registry(a.lang, cfg, words, f"known:{os.path.basename(a.file)}")
    print(f"registry: {before} -> {len(config.load_registry(a.lang))}")


def cmd_sync(a):
    """Headwords = text bolded at the very start of a card side (**word** ...), the reading-card format."""
    from srs import mochi
    cfg = config.load(a.lang)
    want = [s.strip() for s in (a.decks or "").split(",") if s.strip()] or cfg.get("scan_decks") or [cfg["default_deck"]]
    decks = [d for d in mochi.live_decks() if d["name"] in want]
    missing = set(want) - {d["name"] for d in decks}
    if missing:
        print(f"decks not found: {', '.join(sorted(missing))}")
    heads = []
    for c in mochi.deck_cards([d["id"] for d in decks]):
        for side in (c.get("content") or "").split("\n---\n"):
            m = re.match(r"\s*\*\*([^*]+)\*\*", side)
            if m and len(m.group(1).split()) <= 5:
                heads.append(m.group(1))
    before = len(config.load_registry(a.lang))
    config.add_to_registry(a.lang, cfg, heads, "mochi-sync")
    print(f"scanned {len(decks)} deck(s); registry: {before} -> {len(config.load_registry(a.lang))}")


def cmd_status(a):
    print(f"registry: {len(config.load_registry(a.lang))} known words")
    for p in batches(a.lang):
        b = json.load(open(p))
        c = {}
        for it in b["items"]:
            c[it["status"]] = c.get(it["status"], 0) + 1
        pushed = sum(1 for it in b["items"] if it["status"] == "ok" and all(t in it["pushed"] for t in b["cards"]))
        print(f"  {os.path.basename(p)}  deck '{b['deck']}'  " + ", ".join(f"{v} {k}" for k, v in sorted(c.items()))
              + f"  | pushed {pushed}/{c.get('ok', 0)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("init"); p.add_argument("lang"); p.add_argument("--name", required=True)
    p.add_argument("--native", default="English"); p.add_argument("--level", default="B2")
    p.add_argument("--variety"); p.add_argument("--deck"); p.set_defaults(f=cmd_init)
    p = sp.add_parser("build"); p.add_argument("target", help="LANG (with LIST) or an existing BATCH.json")
    p.add_argument("list", nargs="?"); p.add_argument("--deck"); p.add_argument("--cards")
    p.add_argument("--name"); p.add_argument("--force", action="store_true"); p.set_defaults(f=cmd_build)
    p = sp.add_parser("redo"); p.add_argument("batch"); p.add_argument("words", nargs="+")
    p.add_argument("--note"); p.set_defaults(f=cmd_redo)
    p = sp.add_parser("preview"); p.add_argument("batch"); p.set_defaults(f=cmd_preview)
    p = sp.add_parser("push"); p.add_argument("batch"); p.add_argument("--limit", type=int)
    p.add_argument("--dry-run", action="store_true"); p.set_defaults(f=cmd_push)
    p = sp.add_parser("known"); p.add_argument("lang"); p.add_argument("file"); p.set_defaults(f=cmd_known)
    p = sp.add_parser("sync"); p.add_argument("lang"); p.add_argument("--decks"); p.set_defaults(f=cmd_sync)
    p = sp.add_parser("status"); p.add_argument("lang"); p.set_defaults(f=cmd_status)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
