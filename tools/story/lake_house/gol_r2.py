# Rulo 2 · Hazırlık — 13–14 Ağustos 1996. Kareler şafakta başlıyor: Deniz'in kaçış planı.
from liblake import *

FRAMES = []

# K1 · Şafak: gölün ortasında yüzen bir baş; karşı kıyıdaki saat kulesi 06:10 (6×6 · dalga)
body = (lake(200, tower_at=(230, 196, 60), time=(6, 10)) + '<circle cx="120" cy="270" r="9" fill="#2A1E16"/>'
        + '<path d="M96 276 q12 -8 24 0 q12 8 24 0" stroke="#E2D6BC" stroke-width="2" fill="none"/>' + dock(350, 0, 140))
FRAMES.append(dict(
    title="Şafak", date=D2, photo=photo(body, ST2, DAWN_DEFS, 'R2 K1 · yüzen baş (120, 270); kule saati 06:10 (230, 153)'),
    art=["..##..", ".####.", "..##..", "......", "#.##.#", ".#..#."],
    hotspots=[hs("gol.r2.t0610", 230, 150, 26, "time", "Sabah yüzüşü", "Karşı kıyıdaki saat kulesi 06:10. Gölün ortasında yüzen biri.", tag="06:10")],
    reaction=turan("Deniz sabahları yüzerdi, biliyordum. Bu kadar açılması yasaktı."),
    search=True))

# K2 · Karşı kıyı: yol kenarında otobüs durağı
body = (rect(0, 0, 300, 400, 'url(#sky)') + '<path d="M0 190 C80 170 200 200 300 180 V400 H0 Z" fill="#8E8A72"/>'
        + rect(0, 270, 300, 30, '#7A6A52') + bus_stop(200, 280, 140) + rect(0, 345, 300, 55, 'url(#water)') + reeds(0, 300, 352))
FRAMES.append(dict(
    title="Karşı kıyı", date=D2, photo=photo(body, ST2, DAWN_DEFS, 'R2 K2 · karşı kıyıda durak (200, 134)'),
    art=["...#.##...", "..#....#..", "..#.##.#..", "..#....#..", "...####...", ".....#....", ".....#....", ".....#....", "....###...", "##########"],
    hotspots=[hs("gol.r2.stop", 200, 140, 34, "clue", "Durak", "Gölün karşı kıyısında, yol kenarında bir otobüs durağı.")],
    reaction=turan("Karşı kıyıdan İzmir otobüsü geçer. Bunu hiç düşünmemiştim."),
    search=True))

# K3 · Kayıkhane: küreklerin ardında muşambaya sarılı sırt çantası (8×8 · çanta)
body = (rect(0, 0, 300, 400, '#4A3B2E') + ''.join(f'<path d="M{x} 0 V400" stroke="#3B2E24" stroke-width="3"/>' for x in range(20, 300, 40))
        + rect(0, 320, 300, 80, '#2E3436') + rect(120, 150, 110, 140, '#5E6A4E', 'rx="16"') + rect(140, 190, 70, 40, '#4E5A3E', 'rx="6"')
        + '<path d="M60 60 L110 330 M90 50 L130 330" stroke="#B8977A" stroke-width="10"/>' + rowboat(150, 350, 0.9, oars=False))
FRAMES.append(dict(
    title="Kayıkhane", date=D2, photo=photo(body, ST2, '', 'R2 K3 · saklanmış çanta (175, 220)'),
    art=["..####..", ".#....#.", "########", "#......#", "#.####.#", "#.#..#.#", "#......#", "########"],
    hotspots=[hs("gol.r2.bag", 175, 220, 44, "clue", "Saklanmış çanta", "Küreklerin ardında, muşambaya sarılı bir sırt çantası.")],
    reaction=turan("Kayıkhaneye hiç girmezdim. Orası Deniz'in yeriydi."),
    search=True))

# K4 · Kumbara: teneke kutuda bozuk paralar ve banknotlar
body = (rect(0, 0, 300, 400, '#6E5238') + tin_box(70, 160, 160, 100) + note(90, 100, 120, 34, ['Ders paraları'], rot=-3, size=15))
FRAMES.append(dict(
    title="Kumbara", date=D2, photo=photo(body, ST2, '', 'R2 K4 · teneke kutuda para (150, 210)'),
    art=["..........", "##########", "#........#", "#.##..##.#", "#.##..##.#", "#........#", "#..####..#", "#........#", "##########", ".........."],
    hotspots=[hs("gol.r2.money", 150, 210, 50, "clue", "Biriken para", "Bozuk paralar, katlanmış banknotlar. Kapağın içinde: \"Ders paraları · 1995–96.\"")],
    reaction=turan("Köyün çocuklarına keman dersi verirdi. Parayı ne yaptığını hiç sormadım."),
    search=False))

# K5 · Saç: kısa saçlı Deniz gülüyor, Elif'in elinde makas
body = (rect(0, 0, 300, 400, '#9A7A58') + person('deniz_short', 120, 170, 1.0, 'laugh') + person('elif', 240, 220, 0.7, 'smile')
        + '<g stroke="#8C847A" stroke-width="5" fill="none"><circle cx="230" cy="330" r="10"/><circle cx="252" cy="330" r="10"/><path d="M236 322 L270 280 M246 322 L212 280"/></g>'
        + ''.join(f'<path d="M{40+i*22} 380 q6 -10 14 0" stroke="#2A1E16" stroke-width="3" fill="none"/>' for i in range(8)))
FRAMES.append(dict(
    title="Saç", date=D2b, photo=photo(body, ST2b, '', 'R2 K5 · kısa saçlı Deniz (120, 170)'),
    art=["#.#..#.#..", ".#....#...", "..#..#....", "...##.....", "...##.....", "..##.#....", ".##..##...", "#.####.#..", "#..##..#..", ".##..##..."],
    hotspots=[hs("gol.r2.hair", 120, 160, 44, "person", "Kısa saç", "Deniz'in uzun saçları yerde. Elif'in elinde makas.", person="deniz")],
    reaction=turan("Saçını annesi gibi uzatırdı. Kesince bağırdım. Meğer tanınmamak içinmiş."),
    search=False))

# K6 · Bilet: tek yön otobüs bileti, 16 Ağustos 05:30
body = rect(0, 0, 300, 400, '#5B4836') + ticket(40, 150, ['GÖLKÖY → İZMİR', '16.08.96   05:30', 'TEK YÖN · KOLTUK 7'], rot=-5)
FRAMES.append(dict(
    title="Bilet", date=D2b, photo=photo(body, ST2b, '', 'R2 K6 · bilet 16.08.96 05:30 (150, 195)'),
    art=["..........", "##########", "#....#...#", "#.##.#.#.#", "#....#...#", "#.##.#.#.#", "#....#...#", "##########", "..........", ".........."],
    hotspots=[hs("gol.r2.t0530", 140, 195, 50, "time", "İlk otobüs", "Tek yön bilet: Gölköy – İzmir, 16 Ağustos, 05:30.", tag="05:30")],
    reaction=turan("Tek yön."),
    search=True))

# K7 · Pencereden: verandada bağıran Turan Bey, karşısında Deniz
body = (rect(0, 0, 300, 400, '#9A7A58') + person('turan', 100, 170, 0.9, 'angry') + person('deniz_short', 220, 200, 0.75, 'down')
        + '<path d="M150 230 l30 -40" stroke="#C7A98A" stroke-width="10" stroke-linecap="round"/>' + glass_overlay())
FRAMES.append(dict(
    title="Pencereden", date=D2b, photo=photo(body, ST2b, '', 'R2 K7 · pencereden: Turan Bey bağırıyor (100, 170)'),
    art=["##########", "#...##...#", "#..#..#..#", "#...##...#", "#..####..#", "#.#.##.#.#", "#...##...#", "#..#..#..#", "#..#..#..#", "##########"],
    hotspots=[hs("gol.r2.shout", 100, 170, 44, "person", "Turan Aksoy", "Kare camın ardından çekilmiş. Ağzı açık, eli havada.", person="turan")],
    reaction=turan("Bu benim. Böyle mi görünüyordum? Kendi sesimi hiç duymamışım."),
    search=False))

# K8 · Kronometre: Elif'in elinde, 22:40
body = (lake(180) + dock(320) + rect(80, 230, 140, 90, '#C7A98A', 'rx="40"') + stopwatch(150, 220, 56, 22, 40))
FRAMES.append(dict(
    title="Kronometre", date=D2b, photo=photo(body, ST2b, DAWN_DEFS, 'R2 K8 · kronometre 22:40 (150, 220)'),
    art=["....##....", ".#.####...", "..#....#..", ".#..#..##.", ".#..#...#.", ".#.####.#.", ".#......#.", "..#.#..#..", "...####...", ".........."],
    hotspots=[hs("gol.r2.watch", 150, 220, 50, "clue", "22 dakika 40 saniye", "Elif'in elinde kronometre. İskeleden karşı kıyıya yüzüş süresi.")],
    reaction=turan("Ölçüyorlarmış. Her sabah. Ben uyurken."),
    search=False))

# K9 · Mektup: gece masada yazan Deniz, kâğıtta "Babacığım,"
body = (rect(0, 0, 300, 400, '#3E3228') + lamp(70, 60, 150, 0.55) + person('deniz_short', 150, 130, 0.8, 'down')
        + rect(0, 260, 300, 140, '#5B4836') + note(70, 280, 160, 90, ['Babacığım,', '', '~~~~ ~~~ ~~~~'], rot=-2, size=18)
        + '<path d="M220 300 L250 250" stroke="#2A221B" stroke-width="6" stroke-linecap="round"/>')
FRAMES.append(dict(
    title="Mektup", date=D2b, photo=photo(body, ST2b, GLOW_DEFS, 'R2 K9 · "Babacığım," (130, 305)'),
    art=["......#.#.", "......##..", "......#...", "#######...", "#....#...#", "#.##.....#", "#........#", "#.####...#", "#........#", "##########"],
    hotspots=[hs("gol.r2.letter", 130, 305, 44, "clue", "Babacığım", "Gece masada yazıyor. Kâğıdın başında tek kelime okunuyor: \"Babacığım,\"")],
    reaction=turan("Bana yazmış. Bu mektubu hiç bulmadım."),
    search=False))

# K10 · Deniz'in yüzü: makineye dümdüz bakıyor
body = rect(0, 0, 300, 400, '#8C7A5E') + person('deniz_short', 150, 170, 1.3, 'flat')
FRAMES.append(dict(
    title="Deniz'in yüzü", date=D2b, photo=photo(body, ST2b, '', 'R2 K10 · Deniz makineye bakıyor'),
    art=["..######..", ".########.", "##.#....##", "#..#..#..#", "#........#", "#...##...#", "#........#", "##.####..#", ".#......#.", "..######.."],
    hotspots=[hs("gol.r2.face", 150, 170, 50, "person", "Deniz Aksoy", "Doğrudan makineye bakıyor. Gülmüyor.", person="deniz")],
    reaction=turan("Annesi hastanedeki son gün bana böyle bakmıştı. \"Korkmuyorum\" demişti."),
    search=False))

SCENES = {}

QUESTION = {
    "text": "Deniz ne planlıyordu?",
    "options": [
        {"id": "run", "text": "Gölü yüzerek geçip kaçmayı",
         "reply": turan("Yüzerek. Benden kaçmak için bir gölü yüzmüş. Benim kızım.")},
        {"id": "exam", "text": "Gizlice sınava gitmeyi",
         "reply": turan("Sınava gidip dönecek biri tek yön bilet almaz.")},
        {"id": "scare", "text": "Babasını korkutmayı",
         "reply": turan("Beni korkutmak isteseydi ortada bırakırdı. Her şeyi saklamış.")},
    ],
    "truth": "run",
    "truthNote": "Ama sabah kayık boş bulundu. Başardı mı?",
    "outro": [
        turan("O sabah kayık gölün ortasındaydı. İskelede havlusu. Jandarma iki hafta aradı."),
        turan("Bu çanta, bu bilet… Hiçbiri bulunmadı. Ya karşıya geçerken boğulduysa?"),
        nar("Son rulonun etiketinde yalnızca bir tarih var: \"15 Ağustos.\"", sfx="bag"),
    ],
}

REEL = {"number": 2, "title": "Hazırlık", "intro": "\"D & E · 2 · gizli.\" İki gün. Kareler sabahın çok erken saatlerinde başlıyor."}
