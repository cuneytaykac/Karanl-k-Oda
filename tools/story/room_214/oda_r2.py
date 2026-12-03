# Rulo 2 · Gölge — 13 Temmuz 1979, Cuma. Göl günü. Selma tekneleri çektiğini sanıyor;
# Yusuf aslında şapkalı adamı belgeliyor. Sonunda yüzük ve yüz: Kemal.
from lib214 import *

ST, D = ST2, D2
FRAMES = []

# K1 · Göl: karşı kıyıda saat kulesi 10:30
body = lake(tower_at=(232, 168, 66), time=(10, 30)) + shore(330) + reeds(0, 90, 340) + person('selma', 110, 300, 0.5, 'smile')
FRAMES.append(dict(
    title="Göl", date=D, photo=photo(body, ST, LAKE_DEFS, 'R2 K1 · kule saati 10:30 (232, 128)'),
    art=["....##....", "...####...", "...#..#...", "...####...", "...####...", "...####...", "..........", "##.##.##.#", ".##.##.##.", ".........."],
    hotspots=[hs("r214.r2.t1030", 232, 128, 30, "time", "Göle vardılar", "Karşı kıyıdaki saat kulesi 10:30'u gösteriyor.", tag="10:30")],
    reaction="Saat kulesi… Kasabanın gölü. O yazdan sonra hiç gitmedim.",
    search=False))

# K2 · Tekneler: iskelenin ucunda şapkalı adam
body = (lake(water_y=200) + rect(170, 250, 130, 14, '#5B4836') + ''.join(f'<path d="M{x} 264 v40" stroke="#4A3B2E" stroke-width="6"/>' for x in (180, 230, 280))
        + hat_figure(272, 250, 70) + '<path d="M40 280 h90 l-14 22 h-62 z" fill="#6E5E47"/><path d="M84 280 v-70 l34 60 z" fill="#E9DFC9"/>')
FRAMES.append(dict(
    title="Tekneler", date=D, photo=photo(body, ST, LAKE_DEFS, 'R2 K2 · iskelede şapkalı adam (272, 214)'),
    art=["....#.....", "....##....", "....###...", "....####..", "....#.....", "##########", ".########.", "..######..", "..........", "#.#.#.#.#."],
    hotspots=[hs("r214.r2.pier", 270, 216, 28, "clue", "İskelede", "İskelenin ucunda şapkalı bir adam. Meydandakiyle aynı şapka.")],
    reaction="Yusuf bu kareyi çekerken \"Tekneler ne güzel\" demişti. Teknelere hiç bakmıyormuş.",
    search=True))

# K3 · Selma suda: ayakları gölde, gülüyor (6×6 · güneş)
body = lake(water_y=230) + shore(250, '#8A7A5C') + person('selma', 150, 170, 0.9, 'laugh') + '<circle cx="250" cy="50" r="22" fill="#F1E8D6" opacity="0.8"/>'
FRAMES.append(dict(
    title="Selma suda", date=D, photo=photo(body, ST, LAKE_DEFS, 'R2 K3 · Selma gülüyor'),
    art=["#.##.#", ".####.", "######", "######", ".####.", "#.##.#"],
    hotspots=[hs("r214.r2.sun", 150, 170, 40, "clue", "Güneşli bir gün", "Selma gölde, ayakları suda. Kareyi Yusuf çekmiş; makine titrememiş.")],
    reaction="Bu karede hâlâ hiçbir şeyden haberim yok. Keşke orada kalsaydım.",
    search=False))

# K4 · Kahvede: pencerenin ardında gazete okuyan şapkalı adam; duvar saati 12:10
body = (rect(0, 0, 300, 400, '#8C7A5E') + window(150, 40, 130, 170, glass='#B8B49A') + hat_figure(214, 200, 110)
        + newspaper(180, 120, 70, 60, 'GÜNAYDIN', '13 TEMMUZ 1979', rot=0) + wall_clock(60, 70, 26, 12, 10)
        + rect(0, 290, 300, 110, '#5B4836') + tea_glass(60, 250, 1.0) + tea_glass(110, 252, 1.0))
FRAMES.append(dict(
    title="Kahvede", date=D, photo=photo(body, ST, '', 'R2 K4 · saat 12:10 (60, 70); camın ardında adam (214, 140)'),
    art=["...#.#....", "..#.#.....", "...#.#....", "..........", "########..", "#########.", "########.#", "#########.", ".######...", "##########"],
    hotspots=[
        hs("r214.r2.t1210", 60, 70, 30, "time", "Kahvede", "Göl kıyısındaki kahve, saat 12:10.", tag="12:10"),
        hs("r214.r2.window", 214, 140, 40, "clue", "Camın ardında", "Dışarıda, pencerenin önünde gazete okuyan şapkalı bir adam. Gazeteyi hiç çevirmiyor."),
    ],
    reaction="O kahvede limonata içtik. Yusuf sürekli kapıya bakıyordu. Ben garsonu bekliyor sandım.",
    search=True))

# K5 · Gazete: gazeteyi tutan el, kare taşlı mühür yüzüğü "K"
body = (rect(0, 0, 300, 400, '#8C7A5E') + newspaper(30, 40, 240, 220, 'GÜNAYDIN', '13 TEMMUZ 1979', rot=-3)
        + f'<path d="M120 400 C120 330 150 290 190 280 L240 270 C258 268 262 290 246 296 L200 306 C170 320 160 360 160 400 Z" fill="{SKIN}"/>'
        + ring(214, 300, 12, 'K'))
FRAMES.append(dict(
    title="Gazete", date=D, photo=photo(body, ST, '', 'R2 K5 · mühür yüzüğü K (214, 290)'),
    art=["...####...", "..#....#..", "..#.##.#..", "..#.##.#..", "..######..", ".##....##.", "##......##", "##......##", ".##....##.", "..######.."],
    hotspots=[hs("r214.r2.ring", 214, 290, 30, "clue", "Mühür yüzüğü", "Gazeteyi tutan elde kare taşlı bir mühür yüzüğü. Taşın üstünde bir harf: K.")],
    reaction="Bu yüzüğü bir yerden tanıyor gibiyim… Yok. Devam et.",
    search=True))

# K6 · Yol: dolmuşun arka camından, peşlerindeki koyu araba
body = hills(170) + fields(170) + road(170) + sedan(110, 280, 0.32) + glass_overlay()
FRAMES.append(dict(
    title="Arkamızda", date=D, photo=photo(body, ST, '', 'R2 K6 · arkadaki koyu araba (152, 262)'),
    art=["....##....", "....##....", "...#..#...", "...#..#...", "..#.##.#..", "..#.##.#..", ".#..##..#.", ".#..##..#.", "#...##...#", "#...##...#"],
    hotspots=[hs("r214.r2.follow", 152, 262, 30, "clue", "Arkamızda", "Dolmuşun arka camından: aynı koyu araba, aynı mesafede, peşlerinde.")],
    reaction="Dönüşte dolmuşa bindik. Yusuf yol boyu arka camdan baktı. \"Manzara\" dedi.",
    search=False))

# K7 · Otel defteri: 116 numaralı oda, K. U., İstanbul (8×8 · defter)
body = (rect(0, 0, 300, 400, '#5B4836') + register_book(20, 80, 260, 220, [
    ("108 · M. Er", "Ankara"), ("112 · Ail. Tan", "Bursa"), ("116 · K. U.", "İstanbul"), ("214 · Y. Kaya", "İstanbul"), ("220 · R. Sezer", "İzmir")]))
FRAMES.append(dict(
    title="Otel defteri", date=D, photo=photo(body, ST, '', 'R2 K7 · defterde 116 K. U. (82, 158)'),
    art=["########", "#..##..#", "#.#..#.#", "#..##..#", "#.#..#.#", "#..##..#", "########", "...##..."],
    hotspots=[hs("r214.r2.register", 82, 160, 34, "clue", "116 · K. U.", "Yusuf otel defterini fotoğraflamış. 116 numaralı odada İstanbul'dan biri kalıyor: K. U.")],
    reaction="K. U.… Uslu benim kızlık soyadım. Hayır. Bir sürü Uslu var.",
    search=False))

# K8 · Balkondan: lambanın altında şapkalı adam yukarı bakıyor, bıyıklı
body = sky() + square_night() + streetlamp(150, 330, 230) + hat_figure(200, 330, 110) + night(0.3) + balcony_rail(340)
FRAMES.append(dict(
    title="Lambanın altında", date=D, photo=photo(body, ST, NIGHT_DEFS + GLOW_DEFS, 'R2 K8 · lambanın altında adam (200, 260)'),
    art=["#######...", "......#...", "......#...", ".....###..", "......#...", "..##..#...", ".####.#...", "..##..#...", ".####.#...", "######.###"],
    hotspots=[hs("r214.r2.lamp", 200, 262, 40, "clue", "Yukarı bakıyor", "Gece, lambanın altında aynı adam. Başını kaldırmış, 214'ün balkonuna bakıyor.")],
    reaction="Bizim balkona bakıyor. Ben o saatte uyuyordum. Yusuf uyumamış.",
    search=False))

# K9 · Koridor: 116'nın kapısı, altından ışık sızıyor
body = rect(0, 0, 300, 400, '#6E5A46') + rect(0, 330, 300, 70, '#4A3B2E') + door(80, 60, 140, 270, '116', light=True) + night(0.3)
FRAMES.append(dict(
    title="116", date=D, photo=photo(body, ST, '', 'R2 K9 · 116 kapısı, altında ışık (150, 332)'),
    art=[".########.", ".#......#.", ".#.#.##.#.", ".#......#.", ".#......#.", ".#.....##.", ".#......#.", ".#......#.", ".#......#.", "##########"],
    hotspots=[hs("r214.r2.door116", 150, 120, 40, "clue", "Uyumayan oda", "Gece yarısı. 116'nın kapısının altından ışık sızıyor. Yusuf koridora çıkıp çekmiş.")],
    reaction="Yusuf koridora mı çıkmış? Gece yarısı, pijamayla? Hiç uyanmadım.",
    search=True))

# K10 · Yüz: lambanın altında adam başını kaldırmış, makineye bakıyor
body = rect(0, 0, 300, 400, '#2A2622') + lamp(150, 20, 200, 0.6) + person('kemal', 150, 200, 1.1, 'angry')
FRAMES.append(dict(
    title="Yüz", date=D, photo=photo(body, ST, GLOW_DEFS, 'R2 K10 · Kemal, şapkalı adamın yüzü'),
    art=["...####...", "...####...", ".########.", "..######..", "..#.##.#..", "..######..", "..#....#..", "..######..", "...####...", ".########."],
    hotspots=[hs("r214.r2.kemal", 150, 200, 44, "person", "Şapkalı adam", "Yusuf'un yakından çekebildiği tek kare. Adam doğrudan makineye bakıyor; fotoğraflandığını biliyor.", person="kemal")],
    reaction="…",
    search=False))

SCENES = {
    3: {"eyebrow": "BUGÜN · ÖĞLEDEN SONRA", "title": "Ağabey", "lines": [
        nar("Selma bir kutu kurabiyeyle geliyor. Tezgâha bırakıp oturuyor.", sfx="doorbell"),
        selma("O sabah ağabeyim Kemal beni almaya geldi. Babam öldükten sonra bana hep o baktı."),
        selma("\"Seni bırakan adama gözyaşı dökme\" dedi. Bavulumu taşıdı, beni İstanbul'a geri götürdü."),
        selma("Yusuf'u zaten hiç sevmemişti. \"Bir öğretmen sana ne verebilir?\" derdi."),
    ]},
}

QUESTION = {
    "text": "Şapkalı adam kim?",
    "options": [
        {"id": "stranger", "text": "Otelde kalan bir yabancı",
         "reply": selma("Bir yabancı bizi iki gün takip etmez. Trenden göle, gölden otele.")},
        {"id": "yusuf_past", "text": "Yusuf'un geçmişinden biri",
         "reply": selma("Yusuf'un kimsesi yoktu. Annesiyle babası o küçükken ölmüş. Borcu da, düşmanı da yoktu.")},
        {"id": "selma_known", "text": "Selma'nın tanıdığı biri",
         "reply": selma("…Evet.")},
    ],
    "truth": "selma_known",
    "truthNote": "Mühür yüzüğü ve otel defterindeki K. U.: Selma'nın ağabeyi Kemal Uslu.",
    "outro": [
        selma("Bu yüzük babamındı. Öldüğünde ağabeyime kaldı. Kemal'e."),
        selma("Kemal o hafta İstanbul'daydı. Bana öyle söyledi. Kırk yedi yıl öyle söyledi."),
        nar("Selma uzun süre susuyor. Sonra çantasını alıp kalkıyor."),
        selma("Üçüncü ruloyu banyo et. Yarın gelirim."),
        nar("Etikette yine Yusuf'un yazısı, ama bu kez aceleyle yazılmış: \"Balayı · 3.\"", sfx="bag"),
    ],
}

REEL = {"number": 2, "title": "Gölge", "intro": "Etikette: \"Balayı · 2.\" Göl günü. Selma, Yusuf'un bütün gün tekne çektiğini sanıyor."}
