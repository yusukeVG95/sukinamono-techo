"""好きなもの手帖：シートの最新データを取り、人ごとの回答・署名と、カバー未作成・カテゴリ未設定のお題を表示する（定期タスク用）"""
import json, hashlib, sys, urllib.request, pathlib
API = "https://script.google.com/macros/s/AKfycbzdD26lbP36KHpwxE3X70mbGEk_Ny3T6EMJY11DuWiYAXz13BaaDbLjiEC-pPN5hv9Lsw/exec"
ROOT = pathlib.Path(__file__).resolve().parent.parent
d = json.load(urllib.request.urlopen(API, timeout=60))
covers = json.loads((ROOT / "data/covers.json").read_text(encoding="utf-8"))
profiles = json.loads((ROOT / "data/profiles.json").read_text(encoding="utf-8"))
cats = json.loads((ROOT / "data/categories.json").read_text(encoding="utf-8"))
manuals = json.loads((ROOT / "data/manuals.json").read_text(encoding="utf-8"))
art = json.loads((ROOT / "data/art.json").read_text(encoding="utf-8"))
people, info = {}, {}
for a in d["answers"]:
    if a["theme"] == "binfo":  # 基本情報（1位＝血液型・MBTI／2位＝部活／3位＝きょうだい）。回答数には数えない
        info[a["name"]] = a["i"]
        continue
    p = people.setdefault(a["name"], {})
    if a["theme"] not in p or p[a["theme"]]["at"] <= a["at"]:
        p[a["theme"]] = a
import re
titles = dict(re.findall(r'\["(b\d+)","[^"]+","([^"]+)"\]', (ROOT / "index.html").read_text(encoding="utf-8")))
titles.update({t["id"]: t["t"] for t in d["themes"]})
out = {"missing_covers": [t for t in d["themes"] if t["id"] not in covers],
       "missing_categories": [t for t in d["themes"] if not t.get("cat") and t["id"] not in cats], "people": []}
for name, p in people.items():
    rows = sorted(f'{k}|' + "|".join(v["i"]) for k, v in p.items() if any(x.strip() for x in v["i"]))
    n, inf = len(rows), [x for x in info.get(name, []) if x.strip()]
    if inf:  # 書いた・直したときも読み解きの更新対象にする
        rows.append("binfo|" + "|".join(info[name]))
    sig = hashlib.sha256("\n".join(rows).encode()).hexdigest()[:12]
    old = profiles.get(name, {})
    m = manuals.get(name)
    # 取扱説明書：基本情報を書いた人に作る。基本情報が変わった・回答が8以上増えた・あとから絵ができたときに直す
    need_m = bool(inf) and n >= 5 and (not m or m["info"] != info[name] or n - m["n"] >= 8 or (name in art and not m.get("parts")))
    out["people"].append({"name": name, "n": n, "sig": sig, "info": inf, "needs_update": n >= 5 and old.get("sig") != sig, "needs_manual": need_m,
                          "answers": [{"theme": titles.get(k, k), "items": [x for x in v["i"] if x.strip()]} for k, v in p.items() if any(x.strip() for x in v["i"])]})
sys.stdout.reconfigure(encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
