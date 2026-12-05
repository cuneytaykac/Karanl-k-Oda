# Göl Evi · case.json üretici. Rulolar gol_r1.py … gol_r3.py içinde yazılır;
# bulmacalar çözücüyle doğrulanır (gerekirse check.repair ile onarılır), fotoğraflar SVG olarak yazılır.
# Kullanım:  python tools/story/lake_house/build.py
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from liblake import nar, turan  # noqa: E402  (önce liblake: kişi eklentileri yüklensin)
from check import check_reel  # noqa: E402
from solvlib import solve  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CASE_DIR = os.path.join(ROOT, 'assets', 'case_files', 'lake_house')
PHOTOS = os.path.join(CASE_DIR, 'photos')
os.makedirs(PHOTOS, exist_ok=True)

TR = str.maketrans('çğıöşüâÇĞİÖŞÜÂ', 'cgiosuaCGIOSUA')


def slug(t):
    return re.sub(r'[^a-z0-9]+', '_', t.translate(TR).lower()).strip('_')[:18]


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


case = {
    "id": "lake_house",
    "number": 3,
    "title": "Göl Evi",
    "summary": "1996 yazı. On yedi yaşındaki Deniz Aksoy bir gece göl evinden kayboldu; sabah kayığı gölün ortasında boş bulundu. Babası otuz yıldır o yazın filmlerini istiyor.",
    "reelCount": 3,
    "tags": ["3 rulo", "30 kare", "Gizem · 12+"],
    "timeline": {
        "title": "16 Ağustos 1996 · Cuma",
        "date": "16 Ağustos 1996",
        "events": [
            {"tag": "06:30", "title": "Kayık boş", "body": "Turan Bey uyandığında Deniz'in yatağı boştu. Kayık gölün ortasında, içinde kimse yok."},
        ],
    },
    "intro": [
        nar("\"Teslim edilmeyenler\" rafının en altındaki torba. Kâğıdı ıslanıp kurumuş. Etiket: \"Göl Evi · Ağustos 1996 · 3 rulo.\"", sfx="bag"),
        nar("Elif adında bir kız getirdi, sırılsıklam. \"Babası sorarsa vermeyin\" dedi; bir daha gelmedi. Turan Bey üç kez sordu. Vermedim. — N.", style="letter"),
        nar("Öğleden sonra zil çalıyor. Kapıda bastonlu, takım elbiseli yaşlı bir adam.", sfx="doorbell"),
        turan("Turan Aksoy. Nermin Hanım bana hep aynı şeyi söyledi. Şimdi dükkân sizin."),
        turan("Kızım Deniz 1996'da göl evinde kayboldu. Sabah kayığı boş bulduk. Cesedi hiç çıkmadı."),
        turan("Doktorlar bana birkaç ay veriyor. Ölmeden onun son yazını görmek istiyorum."),
    ],
    "people": [
        {"id": "turan", "name": "Turan Aksoy", "initial": "T", "role": "Deniz'in babası · 76 · emekli hâkim", "known": True},
        {"id": "deniz", "name": "Deniz Aksoy", "initial": "D", "role": "1996'da 17 yaşında · gölde kayboldu", "known": True},
        {"id": "elif", "name": "Elif Tan", "initial": "E", "role": "Deniz'in en yakın arkadaşı · 1996'da 17", "known": False},
    ],
    "reels": [],
}

ok = True
for n in range(1, 4):
    m, notes = check_reel(f'gol_r{n}')
    for line in notes:
        print(f'  R{n} {line}')
        if 'ONARILAMADI' in line:
            ok = False
    frames = []
    for i, f in enumerate(m.FRAMES, 1):
        name = f'r{n}_k{i}_{slug(f["title"])}.svg'
        write(os.path.join(PHOTOS, name), f['photo'])
        fr = {"number": i, "title": f["title"], "date": f["date"], "puzzle": f["art"], "photo": f"photos/{name}",
              "hotspots": f["hotspots"], "reaction": f["reaction"], "search": bool(f["search"])}
        if i in m.SCENES:
            fr["scene"] = m.SCENES[i]
        frames.append(fr)
    case["reels"].append({**m.REEL, "question": m.QUESTION, "frames": frames})
    if hasattr(m, 'FINALE'):
        case["finale"] = m.FINALE
    for name, svg in getattr(m, 'ENDING_PHOTOS', {}).items():
        write(os.path.join(PHOTOS, f'{name}.svg'), svg)

# ---- Doğrulama
SOUNDS = {f[:-4] for f in os.listdir(os.path.join(ROOT, 'assets', 'audio')) if f.endswith('.wav')}
PEOPLE = {p["id"] for p in case["people"]}


def lines_of(c):
    yield from c["intro"]
    for rl in c["reels"]:
        q = rl.get("question") or {}
        yield from q.get("outro", [])
        for o in q.get("options", []):
            if o.get("reply"):
                yield o["reply"]
        for f in rl["frames"]:
            if f.get("scene"):
                yield from f["scene"]["lines"]
            if f.get("reaction"):
                yield f["reaction"]
    fin = c.get("finale")
    if fin:
        yield from fin["intro"]
        yield from fin["epilogue"]
        for o in fin["options"]:
            yield from o["ending"]


for l in lines_of(case):
    assert l.get("speaker") is None or l["speaker"] in PEOPLE, ("bilinmeyen kişi", l)
    assert l.get("style") in (None, "paper", "letter", "photo"), l
    if l.get("style") == "photo":
        assert os.path.exists(os.path.join(ROOT, l["image"])), ("fotoğraf yok", l["image"])
    assert l.get("sfx") is None or l["sfx"] in SOUNDS, ("bilinmeyen ses", l.get("sfx"))

for rl in case["reels"]:
    s = sum(1 for f in rl["frames"] if f["search"])
    assert 2 <= s <= 4, ("rulo başına 2–4 arama karesi", rl["number"], s)
    for f in rl["frames"]:
        rows = f["puzzle"]
        r = solve(rows)
        good = r != 'contra' and r[0] == 0 and r[1]
        print(f"R{rl['number']}K{f['number']:<2} {len(rows[0])}x{len(rows):<2} {'OK' if good else 'HATA ' + str(r)}  {f['title']}")
        ok &= bool(good)
        for h in f["hotspots"]:
            assert h["x"] - h["r"] >= 0 and h["y"] - h["r"] >= 0 and h["x"] + h["r"] <= 300 and h["y"] + h["r"] <= 400, h["id"]
            assert h.get("person") is None or h["person"] in PEOPLE, h["id"]
ids = [h["id"] for rl in case["reels"] for f in rl["frames"] for h in f["hotspots"]]
assert len(ids) == len(set(ids)), 'hotspot kimlikleri tekrar ediyor'
for name in os.listdir(PHOTOS):
    svg = open(os.path.join(PHOTOS, name), encoding='utf-8').read()
    assert 'viewBox="0 0 300 400"' in svg, name
    for bad in ('<filter', '<mask', '<pattern', '<style', '<image'):
        assert bad not in svg, (name, bad)
assert ok, 'tek çözümlü olmayan bulmaca var'

write(os.path.join(CASE_DIR, 'case.json'), json.dumps(case, ensure_ascii=False, indent=1) + '\n')
print('yazıldı', os.path.relpath(os.path.join(CASE_DIR, 'case.json'), ROOT))

# ---- Hikâye kitabı: içerikten üretilir, elle düzenlenmez.
out = [f"# {case['title']} · hikâye kitabı", '', '> Bu dosya `build.py` tarafından üretilir; içerik `oda_r*.py` dosyalarındadır.', '',
       case['summary'], '', '## Giriş', '']
out += [f"- **{l['speaker'] or 'anlatı'}**: {l['text']}" for l in case['intro']]
for rl in case['reels']:
    q = rl['question']
    out += ['', f"## Rulo {rl['number']} · {rl['title']}", '', rl['intro'], '', '| # | Kare | Tarih | Izgara | İpuçları | Tepki |', '|---|---|---|---|---|---|']
    for f in rl['frames']:
        clues = '<br>'.join(f"{'🔍 ' if f['search'] else ''}{h['title']}{' (' + h['tag'] + ')' if h.get('tag') else ''}" for h in f['hotspots'])
        out.append(f"| {f['number']} | {f['title']} | {f['date']} | {len(f['puzzle'][0])}×{len(f['puzzle'])} | {clues} | {f['reaction']['text']} |")
    out += ['', f"**Soru:** {q['text']}  ", '**Şıklar:** ' + ' · '.join(('**' + o['text'] + '**') if o['id'] == q['truth'] else o['text'] for o in q['options'])]
fin = case['finale']
out += ['', '## Final', '', f"**{fin['question']}**", '']
for o in fin['options']:
    out += [f"### {o['text']}", '', o['detail'], ''] + [f"- **{l['speaker'] or 'anlatı'}**: {l['text']}" for l in o['ending']] + ['']
write(os.path.join(HERE, 'STORY.md'), '\n'.join(out) + '\n')
print('yazıldı tools/story/lake_house/STORY.md')
