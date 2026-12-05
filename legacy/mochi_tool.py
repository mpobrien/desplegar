#!/usr/bin/env python3
"""Mochi helper. Key from env MOCHI_API_KEY, else prompted (hidden).
  python3 mochi_tool.py dump                 -> writes all_cards.json (every card in every deck)
  python3 mochi_tool.py apply JOBS.json [--limit N]   -> applies prepared updates, resumable
  python3 mochi_tool.py rotate pilot.json [--dry-run] -> swap a new context onto mature cards
  python3 mochi_tool.py import import_jobs.json [--limit N] -> ONE-TIME: P clozes -> productive cards, archive R/X cards
  python3 mochi_tool.py import new_jobs.json [--limit N]    -> add the new C1 / connector cards (creates decks by name)
  python3 mochi_tool.py triage triage_jobs.json [--limit N] -> archive cloze cards of R words, both cards of X words
  python3 mochi_tool.py release prod.json [N] [--dry-run]   -> create productive cards (all written ones, or the next N)
  python3 mochi_tool.py rotate prod.json [--dry-run]        -> weekly: archive clozes of words whose productive card
                                                               has been reviewed; rotate contexts on mature cards
"""
import json, sys, os, time, base64, getpass, urllib.request, urllib.error, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://app.mochi.cards/api/"
KEY = os.environ.get("MOCHI_API_KEY") or getpass.getpass("Mochi API key: ")
AUTH = "Basic " + base64.b64encode((KEY + ":").encode()).decode()

def req(method, path, body=None, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(6):
        r = urllib.request.Request(url, data=data, method=method,
                                   headers={"Authorization": AUTH, "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                return json.loads(resp.read() or b"null")
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** attempt); continue
            raise SystemExit(f"HTTP {e.code} on {method} {path}: {e.read()[:300]!r}")
        except (TimeoutError, urllib.error.URLError, ConnectionError) as e:
            print(f"  network problem ({e.__class__.__name__}), retrying in {2**attempt}s...")
            time.sleep(2 ** attempt); continue
    raise SystemExit(f"gave up on {method} {path}")

def paged(path, params=None):
    params = dict(params or {}); out = []
    while True:
        j = req("GET", path, params=params)
        out += j.get("docs", [])
        bm = j.get("bookmark")
        if not bm or not j.get("docs"): return out
        params["bookmark"] = bm

def dump():
    decks = paged("decks")
    cards = []
    for d in decks:
        cs = paged("cards", {"deck-id": d["id"], "limit": 100})
        print(f"{d['name']}: {len(cs)}")
        cards += cs
    keep = ("id", "content", "deck-id", "template-id", "fields", "tags", "name")
    slim = [{k: c.get(k) for k in keep if k in c} for c in cards]
    for c, full in zip(slim, cards):
        c["reviewed"] = bool(full.get("reviews"))
    json.dump({"decks": decks, "cards": slim}, open(os.path.join(HERE, "all_cards.json"), "w"), ensure_ascii=False)
    print(f"saved {len(slim)} cards from {len(decks)} decks to all_cards.json")

def apply(jobs_path, limit=None):
    jobs = json.load(open(jobs_path))
    done_path = os.path.join(HERE, "done_" + os.path.basename(jobs_path).replace(".json", "") + ".txt") if "fix" in jobs_path or "english" in jobs_path else os.path.join(HERE, "done_ids.txt")
    done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
    todo = [j for j in jobs if j["id"] not in done]
    if limit: todo = todo[:limit]
    print(f"{len(jobs)} jobs, {sum(j['id'] in done for j in jobs)} already done, applying {len(todo)}")
    with open(done_path, "a") as log:
        for n, j in enumerate(todo, 1):
            if j["kind"] == "read":
                f = j["fields"]
                content = f["name"]["value"] + "\n---\n" + f["KTQDo6mx"]["value"].replace("\n\n---\n\n", "\n---\n")
                body = {"content": content, "template-id": j["template"], "fields": f}
            elif j["kind"] == "create":
                req("POST", "cards", {"content": j["content"], "deck-id": j["deck"]})
                log.write(j["id"] + "\n"); log.flush(); time.sleep(0.15); continue
            else:
                body = {"content": j["content"]}
            req("POST", f"cards/{j['id']}", body)
            log.write(j["id"] + "\n"); log.flush()
            if n % 50 == 0: print(f"  {n}/{len(todo)}")
            time.sleep(0.15)
    print("done")

def addenglish(map_path):
    m = json.load(open(map_path))
    decks = paged("decks")
    todo = []
    for d in decks:
        if d["name"].startswith("NASM"): continue
        for c in paged("cards", {"deck-id": d["id"], "limit": 100}):
            ct = c.get("content") or ""
            if "{{" not in ct or "\n---\n" in ct: continue
            key = ct.split("\n\n*(")[0].strip()
            if key in m: todo.append((c["id"], ct.rstrip() + "\n---\n" + m[key]))
    print(f"adding English to {len(todo)} cloze cards")
    for n, (cid, ct) in enumerate(todo, 1):
        req("POST", f"cards/{cid}", {"content": ct})
        if n % 50 == 0: print(f"  {n}/{len(todo)}")
        time.sleep(0.15)
    print("done")

_deck_cards = {}
def resolve_cloze(id_, deck, key):
    """Return the id of a cloze card: known id, or found in its deck by its sentence (cards created by batch3)."""
    if id_: return id_
    if not key: return None
    if deck not in _deck_cards: _deck_cards[deck] = paged("cards", {"deck-id": deck, "limit": 100})
    for c in _deck_cards[deck]:
        if "{{" in (c.get("content") or "") and c["content"].split("\n\n*(")[0].strip() == key: return c["id"]
    return None

def archive(card_id, check=False):
    req("POST", f"cards/{card_id}", {"archived?": True})
    if check:
        c = req("GET", f"cards/{card_id}")
        if c.get("archived?") is not True:
            raise SystemExit(f"archiving didn't take on {card_id} (fields: {sorted(c)}); stopping, nothing else changed")
        print(f"  check ok: {card_id} is archived")

def triage(jobs_path, limit=None):
    jobs = json.load(open(jobs_path))
    done_path = os.path.join(HERE, "done_triage.txt")
    done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
    key = lambda j: f"{j['n']}-{j['what']}"
    todo = [j for j in jobs if key(j) not in done]
    if limit: todo = todo[:limit]
    print(f"{len(jobs)} archive jobs, {len(jobs) - len([j for j in jobs if key(j) not in done])} already done, doing {len(todo)}")
    missing = 0
    with open(done_path, "a") as log:
        for k, j in enumerate(todo, 1):
            cid = resolve_cloze(j.get("id"), j.get("cloze_deck"), j.get("cloze_key"))
            if not cid: missing += 1; print(f"  word {j['n']}: cloze card not found, skipped"); continue
            archive(cid, check=(k == 1))
            log.write(key(j) + "\n"); log.flush()
            if k % 100 == 0: print(f"  {k}/{len(todo)}")
            time.sleep(0.15)
    print(f"done ({missing} not found)")

_decks = {}
def deck_by_name(name):
    """Id of the deck with this name; created on first use if it doesn't exist."""
    if name not in _decks:
        hit = [d for d in paged("decks") if d.get("name") == name and not d.get("archived?") and not d.get("trashed?")]
        _decks[name] = hit[0]["id"] if hit else req("POST", "decks", {"name": name})["id"]
    return _decks[name]

def do_import(jobs_path, limit=None):
    jobs = json.load(open(jobs_path))
    done_path = os.path.join(HERE, "done_import.txt")
    done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
    todo = [j for j in jobs if j["key"] not in done]
    if limit: todo = todo[:limit]
    print(f"{len(jobs)} jobs, {len(jobs) - len([j for j in jobs if j['key'] not in done])} already done, doing {len(todo)}")
    missing, checked = [], False
    with open(done_path, "a") as log:
        for k, j in enumerate(todo, 1):
            if j["op"] == "new":
                req("POST", "cards", {"content": j["content"], "deck-id": deck_by_name(j["deck_name"])})
            elif j["op"] == "create":
                deck = req("GET", f"cards/{j['read']}")["deck-id"]
                req("POST", "cards", {"content": j["content"], "deck-id": deck})
            else:
                cid = resolve_cloze(j.get("id"), j.get("cloze_deck"), j.get("cloze_key"))
                if not cid: missing.append(j["key"]); continue
                if j["op"] == "rewrite":
                    req("POST", f"cards/{cid}", {"content": j["content"]})
                else:
                    archive(cid, check=not checked); checked = True
            log.write(j["key"] + "\n"); log.flush()
            if k % 100 == 0: print(f"  {k}/{len(todo)}")
            time.sleep(0.15)
    print(f"done. {len(missing)} card(s) not found" + (f": {missing}" if missing else ""))

def release(prod_path, count, dry=False):
    from datetime import datetime, timezone
    P = json.load(open(prod_path))
    todo = [it for it in P["items"] if not it.get("card_id")][:count]
    print(f"releasing {len(todo)} productive cards" + (" (dry run)" if dry else ""))
    for k, it in enumerate(todo, 1):
        deck = req("GET", f"cards/{it['read']}")["deck-id"]
        cloze = resolve_cloze(it.get("cloze"), it.get("cloze_deck"), it.get("cloze_key"))
        print(f"  {it['key']}: new card in deck {deck}" + ("" if cloze else " (no cloze card found)"))
        if dry: continue
        new = req("POST", "cards", {"content": it["variants"][it["variant"]], "deck-id": deck})
        it["card_id"] = new["id"]; it["cloze"] = cloze; it["cloze_archived"] = False
        it["released_at"] = datetime.now(timezone.utc).isoformat()
        json.dump(P, open(prod_path, "w"), ensure_ascii=False, indent=1)
        time.sleep(0.15)
    left = sum(1 for it in P["items"] if not it.get("card_id"))
    print(f"done; {left} written but not yet released")

def _when(v):
    """Mochi dates may be ISO strings or {"date": "..."}; return aware datetime or None."""
    from datetime import datetime, timezone
    if isinstance(v, dict): v = v.get("date")
    if not isinstance(v, str): return None
    try:
        d = datetime.fromisoformat(v.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except ValueError: return None

_checked = False
def _set_checked():
    global _checked; _checked = True

def rotate(pilot_path, dry=False):
    """For each pilot item: if its last review came after the last rotation and the interval it was
    given is >= min_days, replace the card content with the next context variant (history is kept)."""
    from datetime import datetime, timezone
    P = json.load(open(pilot_path)); min_days = P.get("min_days", 21); changed = 0
    for it in P["items"]:
        if not it.get("card_id"): continue
        c = req("GET", f"cards/{it['card_id']}")
        revs = c.get("reviews") or []
        if not revs: print(f"  {it['key']}: not reviewed yet"); continue
        if it.get("cloze") and it.get("cloze_archived") is False:
            print(f"  {it['key']}: first review done -> archive old cloze {it['cloze']}")
            if not dry: archive(it["cloze"], check=not _checked); it["cloze_archived"] = True; _set_checked()
        last = revs[-1]; when, due = _when(last.get("date")), _when(last.get("due"))
        if not when or not due:
            print(f"  {it['key']}: can't read review dates, review keys = {sorted(last)} -> {last}"); continue
        interval = (due - when).days
        rot = _when(it.get("rotated_at"))
        status = f"interval {interval}d, last review {when.date()}"
        if interval < min_days or (rot and when <= rot):
            print(f"  {it['key']}: keep ({status})"); continue
        nxt = (it["variant"] + 1) % len(it["variants"])
        print(f"  {it['key']}: ROTATE to context {nxt + 1}/{len(it['variants'])} ({status})")
        if not dry:
            req("POST", f"cards/{it['card_id']}", {"content": it["variants"][nxt]})
            it["variant"] = nxt; it["rotated_at"] = datetime.now(timezone.utc).isoformat(); changed += 1
            time.sleep(0.15)
    if not dry: json.dump(P, open(pilot_path, "w"), ensure_ascii=False, indent=1)
    print(f"rotated {changed} card(s)" + (" (dry run, nothing changed)" if dry else ""))

if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    if sys.argv[1] == "dump": dump()
    elif sys.argv[1] == "addenglish": addenglish(sys.argv[2])
    elif sys.argv[1] == "apply":
        lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
        apply(sys.argv[2], lim)
    elif sys.argv[1] == "import":
        lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
        do_import(sys.argv[2], lim)
    elif sys.argv[1] == "triage":
        lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
        triage(sys.argv[2], lim)
    elif sys.argv[1] == "release":
        nums = [a for a in sys.argv[3:] if a.isdigit()]
        release(sys.argv[2], int(nums[0]) if nums else 10**6, "--dry-run" in sys.argv)
    elif sys.argv[1] == "rotate": rotate(sys.argv[2], "--dry-run" in sys.argv)
    else: print(__doc__)
