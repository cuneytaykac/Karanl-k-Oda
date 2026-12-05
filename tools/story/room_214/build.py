# Oda 214 · case.json üretici. Rulolar oda_r1.py … oda_r4.py içinde yazılır;
# bulmacalar çözücüyle doğrulanır (gerekirse check.repair ile onarılır), fotoğraflar SVG olarak yazılır.
# Kullanım:  python tools/story/room_214/build.py
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from lib214 import nar, selma  # noqa: E402  (önce lib214: kişi eklentileri yüklensin)
from check import check_reel  # noqa: E402
from solvlib import solve  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CASE_DIR = os.path.join(ROOT, 'assets', 'case_files', 'room_214')
PHOTOS = os.path.join(CASE_DIR, 'photos')
os.makedirs(PHOTOS, exist_ok=True)

TR = str.maketrans('çğıöşüâÇĞİÖŞÜÂ', 'cgiosuaCGIOSUA')


def slug(t):
    return re.sub(r'[^a-z0-9]+', '_', t.translate(TR).lower()).strip('_')[:18]


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


case = {
    "id": "room_214",
    "number": 2,
    "title": "Oda 214",
    "summary": "1979 yazı. Yusuf Kaya balayının üçüncü sabahı Oda 214'ten bir notla kayboldu: \"Beni arama. Affet.\" Karısı Selma kırk yedi yıl terk edildiğine inandı. Balayı filmleri hâlâ senin dükkânında.",
    "reelCount": 4,
    "tags": ["4 rulo", "40 kare", "Gizem · 12+"],
    "timeline": {
        "title": "15 Temmuz 1979 · Pazar",
        "date": "15 Temmuz 1979",
        "events": [
            {"tag": "07:00", "title": "Yusuf yok", "body": "Selma uyandığında Yusuf da valizi de yoktu. Yastıkta bir not ve alyans."},
        ],
    },
    "intro": [
        nar("\"Teslim edilmeyenler\" dolabında bir torba: dört rulo film. Etiket: \"S. Kaya · Oda 214 · Temmuz 1979.\"", sfx="bag"),
        nar("Selma Hanım'a üç kez yazdım; gelmedi. Film onun, izinsiz banyo edemem. Bu filmlere bakmadan onu ne affetsin ne suçlasın. — N.", style="letter"),
        nar("Ertesi sabah dükkânın zili çalıyor. Kapıda, elinde bir zarfla yaşlı bir kadın.", sfx="doorbell"),
        selma("Nermin Hanım ölmeden önce bana bir mektup yazmış. Filmlerim hâlâ buradaymış."),
        selma("1979 yazı. Balayımızın üçüncü sabahı uyandım; kocam yoktu. Yastıkta bir not: \"Beni arama. Affet.\""),
        selma("Kırk yedi yıl o filmlere bakmadım. Bugün bakmak istiyorum. Neden gittiğini görmek istiyorum."),
    ],
    "people": [
        {"id": "selma", "name": "Selma Kaya", "initial": "S", "role": "Yusuf'un karısı · 69 · emekli terzi", "known": True},
        {"id": "yusuf", "name": "Yusuf Kaya", "initial": "Y", "role": "İlkokul öğretmeni · 1979'da kayboldu", "known": True},
        {"id": "kemal", "name": "Kemal Uslu", "initial": "K", "role": "Selma'nın ağabeyi · 1979'da 31 yaşında", "known": False},
    ],
    "reels": [],
}

ok = True
for n in range(1, 5):
    m, notes = check_reel(f'oda_r{n}')
    for line in notes:
        print(f'  R{n} {line}')
        if 'ONARILAMADI' in line:
            ok = False
    frames = []
    for i, f in enumerate(m.FRAMES, 1):
        name = f'r{n}_k{i}_{slug(f["title"])}.svg'
        write(os.path.join(PHOTOS, name), f['photo'])
        fr = {"number": i, "title": f["title"], "date": f["date"], "puzzle": f["art"], "photo": f"photos/{name}",
              "hotspots": f["hotspots"], "reaction": selma(f["reaction"]), "search": bool(f["search"])}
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
    out += ['', f"## Rulo {rl['number']} · {rl['title']}", '', rl['intro'], '', '| # | Kare | Tarih | Izgara | İpuçları | Selma |', '|---|---|---|---|---|---|']
    for f in rl['frames']:
        clues = '<br>'.join(f"{'🔍 ' if f['search'] else ''}{h['title']}{' (' + h['tag'] + ')' if h.get('tag') else ''}" for h in f['hotspots'])
        out.append(f"| {f['number']} | {f['title']} | {f['date']} | {len(f['puzzle'][0])}×{len(f['puzzle'])} | {clues} | {f['reaction']['text']} |")
    out += ['', f"**Soru:** {q['text']}  ", '**Şıklar:** ' + ' · '.join(('**' + o['text'] + '**') if o['id'] == q['truth'] else o['text'] for o in q['options'])]
fin = case['finale']
out += ['', '## Final', '', f"**{fin['question']}**", '']
for o in fin['options']:
    out += [f"### {o['text']}", '', o['detail'], ''] + [f"- **{l['speaker'] or 'anlatı'}**: {l['text']}" for l in o['ending']] + ['']
write(os.path.join(HERE, 'STORY.md'), '\n'.join(out) + '\n')
print('yazıldı tools/story/room_214/STORY.md')
