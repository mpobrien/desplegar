"""Minimal Mochi REST client. Key from MOCHI_API_KEY, else prompted (hidden)."""
import base64, getpass, json, os, time, urllib.error, urllib.parse, urllib.request

BASE = "https://app.mochi.cards/api/"
_auth = None


def _header():
    global _auth
    if _auth is None:
        key = os.environ.get("MOCHI_API_KEY") or getpass.getpass("Mochi API key: ")
        _auth = "Basic " + base64.b64encode((key + ":").encode()).decode()
    return _auth


def req(method, path, body=None, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(6):
        r = urllib.request.Request(url, data=data, method=method, headers={
            "Authorization": _header(), "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                return json.loads(resp.read() or b"null")
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** attempt); continue
            raise SystemExit(f"Mochi HTTP {e.code} on {method} {path}: {e.read()[:300]!r}")
        except (TimeoutError, urllib.error.URLError, ConnectionError) as e:
            print(f"  network problem ({e.__class__.__name__}), retrying in {2 ** attempt}s...")
            time.sleep(2 ** attempt)
    raise SystemExit(f"gave up on {method} {path}")


def paged(path, params=None):
    params = dict(params or {}); out = []
    while True:
        j = req("GET", path, params=params)
        out += j.get("docs", [])
        bm = j.get("bookmark")
        if not bm or not j.get("docs"):
            return out
        params["bookmark"] = bm


def live_decks():
    return [d for d in paged("decks") if not d.get("archived?") and not d.get("trashed?")]


_deck_ids = {}
def deck_id(name):
    """Id of the deck with this name; created if it doesn't exist."""
    if name not in _deck_ids:
        hit = [d for d in live_decks() if d.get("name") == name]
        _deck_ids[name] = hit[0]["id"] if hit else req("POST", "decks", {"name": name})["id"]
    return _deck_ids[name]


def create_card(deck_name, content):
    return req("POST", "cards", {"content": content, "deck-id": deck_id(deck_name)})["id"]


def deck_cards(deck_ids):
    out = []
    for d in deck_ids:
        out += paged("cards", {"deck-id": d, "limit": 100})
    return out
