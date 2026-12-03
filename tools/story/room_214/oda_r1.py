# Rulo 1 · Balayı — 12 Temmuz 1979, Perşembe. Selma ile Yusuf kasabaya varıyor.
# Arka planda, fark edilmeden: şapkalı adam ve İstanbul plakalı koyu araba.
from lib214 import *

ST, D = ST1, D1
FRAMES = []

# K1 · İstasyon: Selma perondaki saatin altında, 14:20 (5×5 · lokomotif)
body = (station((14, 20)) + train(-60, 180, 0.9) + person('selma', 214, 250, 0.62, 'laugh')
        + suitcase(150, 330, 70, 46))
FRAMES.append(dict(
    title="İstasyon", date=D, photo=photo(body, ST, SKY_DEFS, 'R1 K1 · Selma, istasyon saati 14:20'),
    art=[".###.", "#####", "#.#.#", "#####", "#...#"],
    hotspots=[hs("r214.r1.selma", 214, 250, 40, "person", "Selma Kaya", "Yirmi iki yaşında; üç günlük gelin. Elbisesini annesi dikmiş.", person="selma")],
    reaction="O elbiseyi annem dikmişti. Trenden iner inmez Yusuf bu kareyi çekti; \"Kasabaya ilk adım\" dedi.",
    search=False))

# K2 · Palas Otel: köşedeki balkon 214 (6×6 · bina)
body = sky() + hotel_front(mark_214=True) + rect(0, 340, 300, 60, '#7A6A52')
FRAMES.append(dict(
    title="Palas Otel", date=D, photo=photo(body, ST, SKY_DEFS, 'R1 K2 · otel cephesi, 214 balkonu (238, 164)'),
    art=["..##..", ".####.", "######", "#.##.#", "######", "##..##"],
    hotspots=[hs("r214.r1.room", 238, 168, 36, "clue", "Oda 214", "İkinci kat, köşedeki balkon. Gar meydanına bakıyor.")],
    reaction="Kasabanın en iyi oteliydi. Yusuf üç aylık maaşını vermişti. \"Balayı bir kere olur\" dedi.",
    search=False))

# K3 · Anahtar: resepsiyon tezgâhı, arkada saat 14:40 (7×7 · anahtar)
body = (rect(0, 0, 300, 400, '#8C7A5E') + wall_clock(220, 80, 30, 14, 40) + rect(0, 250, 300, 150, '#5B4836')
        + rect(0, 240, 300, 14, '#7A634B') + key(120, 190, 1.2))
FRAMES.append(dict(
    title="Anahtar", date=D, photo=photo(body, ST, '', 'R1 K3 · 214 anahtarı, saat 14:40 (220, 80)'),
    art=["..###..", ".#...#.", ".#...#.", "..###..", "...#...", "...##..", "...##.."],
    hotspots=[hs("r214.r1.t1440", 220, 80, 34, "time", "Odaya yerleştiler", "Resepsiyondaki saat 14:40. Anahtar 214'ün.", tag="14:40")],
    reaction="Anahtarı ben almak istemiştim. Resepsiyondaki çocuk \"Gelin hanım yük taşımaz\" deyip Yusuf'a verdi.",
    search=True))

# K4 · Yusuf: balkonda, boynunda makine kayışı — Selma çekmiş (8×8 · fotoğraf makinesi)
body = (sky() + rect(0, 220, 300, 180, '#A8966E') + person('yusuf', 150, 170, 1.0, 'laugh')
        + '<path d="M110 236 Q150 290 190 236" stroke="#1C1714" stroke-width="4" fill="none"/>'
        + balcony_rail(320))
FRAMES.append(dict(
    title="Yusuf", date=D, photo=photo(body, ST, SKY_DEFS, 'R1 K4 · Yusuf balkonda, kareyi Selma çekmiş'),
    art=["..##....", "########", "#..##..#", "#.#..#.#", "#.#..#.#", "#..##..#", "########", "........"],
    hotspots=[hs("r214.r1.yusuf", 150, 170, 40, "person", "Yusuf Kaya", "Yirmi yedi yaşında, ilkokul öğretmeni. Makinesini düğünden bir hafta önce almış.", person="yusuf")],
    reaction="Bu kareyi ben çektim. Makineyi ilk kez tutuyordum; bak, biraz eğri. Yusuf bana gülüyordu.",
    search=False))

# K5 · Meydan: balkondan aşağısı; koyu arabanın yanında şapkalı adam yukarı bakıyor
body = (sky() + rect(0, 120, 300, 280, '#8A7E6A') + ''.join(f'<path d="M0 {y} H300" stroke="#7A6E5A" stroke-width="2"/>' for y in range(140, 400, 22))
        + '<ellipse cx="90" cy="250" rx="50" ry="18" fill="#6E665A"/><rect x="82" y="200" width="16" height="50" fill="#6E665A"/>'
        + sedan(150, 300, 0.5) + hat_figure(240, 300, 60) + balcony_rail(340))
FRAMES.append(dict(
    title="Meydan", date=D, photo=photo(body, ST, SKY_DEFS, 'R1 K5 · şapkalı adam arabanın yanında (240, 266)'),
    art=["..........", "...####...", "...####...", "...####...", ".########.", "....##....", "...####...", "..######..", "..######..", "..######.."],
    hotspots=[hs("r214.r1.hatman", 240, 268, 30, "clue", "Şapkalı adam", "Meydanda, koyu renk bir arabanın yanında şapkalı bir adam. Yüzü otele, yukarıya dönük.")],
    reaction="Meydan… Bu adamı hiç fark etmemiştim. Herhalde birini bekliyordur.",
    search=True))

# K6 · Akşam yemeği: Selma masada, arkadaki aynada barda oturan şapkalı adam; saat 20:15
body = (rect(0, 0, 300, 400, '#5A4636') + rect(170, 30, 110, 140, '#8C9490', f'stroke="#C9A34E" stroke-width="6"')
        + hat_figure(222, 160, 90, '#2E2A26') + wall_clock(60, 70, 26, 20, 15)
        + person('selma', 120, 200, 0.8, 'smile') + rect(0, 300, 300, 100, '#E2D6BC') + tea_glass(200, 280, 0.9)
        + '<rect x="60" y="276" width="10" height="30" fill="#F1E8D6"/><circle cx="65" cy="270" r="5" fill="#F6C860"/>')
FRAMES.append(dict(
    title="Akşam yemeği", date=D, photo=photo(body, ST, '', 'R1 K6 · saat 20:15 (60, 70); aynada şapkalı adam (222, 110)'),
    art=["..........", ".########.", ".########.", "..######..", "...####...", "....##....", "....##....", "....##....", "..######..", ".........."],
    hotspots=[
        hs("r214.r1.t2015", 60, 70, 30, "time", "Akşam yemeği", "Otelin lokantası, saat 20:15.", tag="20:15"),
        hs("r214.r1.mirror", 222, 110, 36, "clue", "Aynada biri", "Duvardaki aynada, barda tek başına oturan şapkalı bir adam. Masaya bakıyor."),
    ],
    reaction="Garson bize şarap getirdi, \"Otelin hediyesi\" dedi. Yusuf \"Kimden?\" diye sordu. Garson omuz silkti.",
    search=False))

# K7 · Gülüşü: Selma balkonda, elinde düğün buketi
body = sky() + rect(0, 250, 300, 150, '#A8966E') + person('selma', 150, 150, 1.0, 'laugh') + bouquet(210, 290, 0.9) + balcony_rail(330)
FRAMES.append(dict(
    title="Gülüşü", date=D, photo=photo(body, ST, SKY_DEFS, 'R1 K7 · Selma ve buket (210, 290)'),
    art=["..##..##..", ".####.###.", ".####.###.", "..##.##...", "....####..", "....###...", ".....#....", "....###...", "...#.#.#..", ".....#...."],
    hotspots=[hs("r214.r1.bouquet", 210, 290, 34, "clue", "Gelin çiçeği", "Selma düğün buketini otele kadar getirmiş. Papatya.")],
    reaction="Bu benim. Bir daha hiç böyle gülmedim.",
    search=False))

# K8 · Gece: balkondan meydan, istasyon saati 22:30; arabada sigara ateşi
body = (sky() + rect(0, 140, 300, 260, '#2E2A26') + wall_clock(60, 90, 22, 22, 30, face='#C8BC9E')
        + streetlamp(30, 300, 170) + sedan(110, 300, 0.62) + '<circle cx="196" cy="262" r="3" fill="#F2A040"/>' + night(0.35) + balcony_rail(340))
FRAMES.append(dict(
    title="Gece", date=D, photo=photo(body, ST, NIGHT_DEFS + GLOW_DEFS, 'R1 K8 · saat 22:30 (60, 90); arabada sigara (196, 262)'),
    art=["..........", "...####...", "..#....#..", ".##....##.", "##########", "##########", "##########", ".##....##.", ".##....##.", ".........."],
    hotspots=[
        hs("r214.r1.t2230", 60, 90, 28, "time", "Araba hâlâ orada", "İstasyon saati 22:30. Koyu araba meydandan hiç ayrılmamış.", tag="22:30"),
        hs("r214.r1.cigarette", 196, 262, 26, "clue", "Sigara ateşi", "Arabanın içinde biri sigara içiyor. Bekliyor."),
    ],
    reaction="Yusuf gece balkona çıkıp sigara içerdi diye bilirdim. Meğer fotoğraf çekiyormuş.",
    search=True))

# K9 · Plaka: arabanın arkası, 34 ile başlayan plaka
body = (rect(0, 0, 300, 400, '#2E2A26') + rect(20, 120, 260, 170, '#24201C', 'rx="20"')
        + '<rect x="30" y="140" width="40" height="24" fill="#A8392E"/><rect x="230" y="140" width="40" height="24" fill="#A8392E"/>'
        + plate(75, 210, '34 KU 112') + streetlamp(260, 400, 120) + night(0.25))
FRAMES.append(dict(
    title="Plaka", date=D, photo=photo(body, ST, GLOW_DEFS, 'R1 K9 · plaka 34 KU 112 (150, 230)'),
    art=["##########", "#........#", "#.##.#.#.#", "#..#.#.#.#", "#.##.###.#", "#..#...#.#", "#.##...#.#", "#........#", "##########", ".........."],
    hotspots=[hs("r214.r1.plate", 150, 230, 44, "clue", "İstanbul plakası", "Plaka 34 ile başlıyor. Kasabada İstanbul plakalı araba pek görülmez.")],
    reaction="Biz İstanbul'dan trenle geldik. Peşimizden arabayla gelen kim olabilir ki?",
    search=True))

# K10 · Yusuf'un yüzü: lambanın ışığında, pencereden aşağı bakıyor — Selma habersiz çekmiş
body = (rect(0, 0, 300, 400, '#3E3228') + rect(170, 40, 110, 200, '#1E1A20', f'stroke="#2A221B" stroke-width="8"')
        + lamp(60, 60, 140, 0.5) + person('yusuf', 140, 180, 1.0, 'angry', look=1))
FRAMES.append(dict(
    title="Yusuf'un yüzü", date=D, photo=photo(body, ST, GLOW_DEFS, 'R1 K10 · Yusuf endişeli, pencereye bakıyor'),
    art=["..######..", ".#......#.", "#..#..#..#", "#.##..##.#", "#........#", "#...##...#", "#........#", "#..####..#", ".#......#.", "..######.."],
    hotspots=[hs("r214.r1.worry", 150, 170, 44, "clue", "Endişe", "Selma onu habersiz çekmiş. Yusuf pencereden aşağı bakıyor, kaşları çatık.")],
    reaction="\"Ne oldu?\" diye sormuştum. \"Hiç, yoruldum\" dedi. Ben de inandım.",
    search=False))

SCENES = {
    4: {"eyebrow": "BUGÜN · DÜKKÂNDA", "title": "Not", "lines": [
        nar("Selma çantasından katlanmış, sararmış bir kâğıt çıkarıyor.", sfx="letter"),
        nar("Beni arama. Affet. — Y.", style="letter"),
        selma("Kırk yedi yıl cüzdanımda taşıdım. Neden atamadım, bilmiyorum."),
        selma("El yazısı onun. Ama Yusuf bana her yazdığında \"Selma'm\" diye başlardı. Bu notta adım bile yok."),
    ]},
}

QUESTION = {
    "text": "Yusuf o gün mutlu muydu?",
    "options": [
        {"id": "happy", "text": "Çok mutluydu",
         "reply": selma("Ben de öyle hatırlıyorum. Ama son kareye bakınca… bilemiyorum artık.")},
        {"id": "worried", "text": "Bir şeyden endişeliydi",
         "reply": selma("Endişe mi? Balayının ilk gecesi? Belki de gitmeyi o gece düşünmeye başlamıştı.")},
        {"id": "regret", "text": "Evlendiğine pişmandı",
         "reply": selma("Kırk yedi yıl ben de bunu düşündüm. Senin ağzından duymak daha da acıttı.")},
    ],
    "truth": "worried",
    "truthNote": "Rulo 2 gösterecek: Yusuf şapkalı adamın peşlerinde olduğunu fark etmişti.",
    "outro": [
        nar("Torbadaki ikinci rulonun etiketinde yine Yusuf'un yazısı: \"Balayı · 2.\"", sfx="bag"),
        selma("Ertesi gün göle gittik. Bütün gün tekne çekti. Ben sıkılmıştım, ona kızmıştım."),
    ],
}

REEL = {"number": 1, "title": "Balayı", "intro": "Torbadaki ilk film. Etikette Yusuf'un el yazısı: \"Balayı · 1.\""}
