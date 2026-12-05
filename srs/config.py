"""Language configs (langs/<code>.json) and per-language data paths (data/<code>/)."""
import json, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DEFAULTS = {
    "native": "English",
    "level": "C1",
    "variety": "",
    "style_notes": "",
    "default_deck": "",
    "cards": ["read", "prod"],
    "labels": {"situation": "Situation", "synonyms": "Syn.", "not_confuse": "Don't confuse with", "words": "words"},
    "articles": [],
    "backend": "auto",        # auto | api | claude
    "model": None,            # None = backend default
    "batch_size": 12,
    "workers": 3,
}


def lang_path(code):
    return os.path.join(ROOT, "langs", f"{code}.json")


def load(code):
    p = lang_path(code)
    if not os.path.exists(p):
        raise SystemExit(f"No config for '{code}'. Create one with:  python3 srs.py init {code} --name <Language>")
    cfg = {**DEFAULTS, **json.load(open(p))}
    cfg["labels"] = {**DEFAULTS["labels"], **cfg.get("labels", {})}
    cfg["code"] = code
    return cfg


def data_dir(code):
    d = os.path.join(ROOT, "data", code)
    os.makedirs(os.path.join(d, "batches"), exist_ok=True)
    return d


def norm(word, cfg):
    """Registry key: lowercase, no parenthetical notes, no leading article."""
    w = re.sub(r"\(.*?\)", "", (word or "").lower()).strip()
    w = re.split(r"[,;/]", w)[0].strip()
    for a in cfg.get("articles", []):
        if w.startswith(a + " "):
            w = w[len(a) + 1:].strip()
    return re.sub(r"\s+", " ", w)


# ---- registry of every word that already has cards ---------------------------------------
def registry_path(code):
    return os.path.join(data_dir(code), "registry.json")


def load_registry(code):
    p = registry_path(code)
    return json.load(open(p)) if os.path.exists(p) else {}


def save_registry(code, reg):
    write_json(registry_path(code), dict(sorted(reg.items())))


def add_to_registry(code, cfg, words, source):
    reg = load_registry(code)
    today = datetime.date.today().isoformat()
    for w in words:
        k = norm(w, cfg)
        if k and k not in reg:
            reg[k] = {"source": source, "added": today}
    save_registry(code, reg)


def write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)
