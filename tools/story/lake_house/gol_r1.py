# Rulo 1 · Son yaz — 12 Ağustos 1996, Pazartesi. Göl evinde Deniz, Elif ve Turan Bey.
# Mutlu tatil kareleri; dikkatli bakınca: yırtılmış konservatuvar mektubu, kilitli keman, takvimde 16 Ağustos.
from liblake import *

ST, D = ST1, D1
FRAMES = []

# K1 · Göl evi: verandada el sallayan Deniz (5×5 · ev)
body = (lake(230) + shore(300, '#6E6A4E') + lake_house(50, 170, 200, 130) + figure(150, 300, 70, '#7A8A9A'))
body += '<path d="M156 240 l16 -22" stroke="#C7A98A" stroke-width="6" stroke-linecap="round"/>'
FRAMES.append(dict(
    title="Göl evi", date=D, photo=photo(body, ST, LAKE_DEFS, 'R1 K1 · göl evi, verandada Deniz (150, 250)'),
    art=["..#..", ".###.", "#####", ".#.#.", ".###."],
    hotspots=[hs("gol.r1.deniz", 150, 255, 34, "person", "Deniz Aksoy", "On yedi yaşında. Verandadan makineye el sallıyor.", person="deniz")],
    reaction=turan("Göl evini Deniz doğduğu yıl aldım. Annesi öldükten sonra her ağustos ikimiz gelirdik."),
    search=False))

# K2 · İskelede: Deniz gülüyor, boynunda walkman kulaklığı (6×6 · iskele)
body = (lake(200) + person('deniz', 150, 170, 1.0, 'laugh')
        + '<path d="M118 160 C118 120 182 120 182 160" stroke="#2A221B" stroke-width="5" fill="none"/><rect x="110" y="152" width="14" height="22" rx="4" fill="#2A221B"/><rect x="176" y="152" width="14" height="22" rx="4" fill="#2A221B"/>'
        + dock(330))
FRAMES.append(dict(
    title="İskelede", date=D, photo=photo(body, ST, LAKE_DEFS, 'R1 K2 · Deniz iskelede gülüyor'),
    art=["......", "..##..", ".####.", "######", "#.##.#", "#.##.#"],
    hotspots=[hs("gol.r1.laugh", 150, 180, 44, "clue", "Kahkaha", "Kulağında walkman, kahkahayla gülüyor. Kareyi Elif çekmiş.")],
    reaction=turan("Bak nasıl gülüyor. O yaz hiç gülmediğini sanıyordum."),
    search=False))

# K3 · Elif: makineyi tutan kıvırcık saçlı kız — bu kareyi Deniz çekmiş (7×7 · makine)
body = (lake(220) + person('elif', 150, 170, 1.0, 'smile')
        + rect(112, 236, 76, 48, '#2A221B', 'rx="6"') + '<circle cx="150" cy="260" r="16" fill="#4E5456" stroke="#8C847A" stroke-width="4"/>' + dock(340))
FRAMES.append(dict(
    title="Elif", date=D, photo=photo(body, ST, LAKE_DEFS, 'R1 K3 · Elif makineyle (150, 170)'),
    art=[".......", "..##...", "#######", "#..#..#", "#.###.#", "#..#..#", "#######"],
    hotspots=[hs("gol.r1.elif", 150, 170, 40, "person", "Elif Tan", "Deniz'in sınıf arkadaşı. Makine onun; bu kareyi Deniz çekmiş.", person="elif")],
    reaction=turan("Elif. Hiç sevmedim o kızı; Deniz'in kafasını o dolduruyor sanırdım. Filmler onun makinesinden."),
    search=False))

# K4 · Keman: verandada keman çalan Deniz, sehpada nota (8×8 · keman)
body = (rect(0, 0, 300, 400, '#9A7A58') + rect(0, 300, 300, 100, '#6E5238')
        + person('deniz', 110, 150, 0.9, 'down') + violin(150, 190, 0.55, -60)
        + '<path d="M60 150 L200 110" stroke="#C8B897" stroke-width="3"/>'
        + music_stand(230, 190, ['Sınav', '2 Eylül']))
FRAMES.append(dict(
    title="Keman", date=D, photo=photo(body, ST, '', 'R1 K4 · Deniz keman çalıyor, sehpada nota (230, 190)'),
    art=["...#....", "...#....", "..###...", ".#####..", "..###...", ".#####..", ".#####..", "..###..."],
    hotspots=[hs("gol.r1.exam", 230, 190, 38, "clue", "Sınav notası", "Nota sehpasında el yazısıyla: \"Sınav · 2 Eylül.\"")],
    reaction=turan("Keman çalardı. Ben ona hep \"hobi\" dedim. Hobi."),
    search=False))

# K5 · Kahvaltı: gazetenin ardında Turan Bey, saat 08:30, dokunulmamış tabak
body = (rect(0, 0, 300, 400, '#8C7A5E') + wall_clock(70, 70, 28, 8, 30) + window(170, 30, 100, 110, glass='#C8BC9E')
        + person('turan', 200, 210, 0.9, 'flat') + newspaper(150, 230, 120, 90, 'GAZETE', '12 AĞUSTOS 1996', rot=-4)
        + rect(0, 310, 300, 90, '#E2D6BC') + '<ellipse cx="80" cy="340" rx="44" ry="12" fill="#F1E8D6" stroke="#B8A88A"/><ellipse cx="220" cy="360" rx="44" ry="12" fill="#F1E8D6" stroke="#B8A88A"/>'
        + '<circle cx="80" cy="336" r="8" fill="#E8C060"/>')
FRAMES.append(dict(
    title="Kahvaltı", date=D, photo=photo(body, ST, '', 'R1 K5 · saat 08:30 (70, 70); Turan Bey gazetenin ardında (205, 200)'),
    art=["...####.#.", ".##....##.", ".#..#...#.", "#...#....#", "#...###..#", "#........#", ".#..#...#.", ".##....##.", "...####...", ".........."],
    hotspots=[
        hs("gol.r1.t0830", 70, 70, 32, "time", "Kahvaltı", "Saat 08:30. Masada iki tabak; biri dokunulmamış.", tag="08:30"),
        hs("gol.r1.turan", 205, 205, 40, "person", "Turan Aksoy", "Kırk altı yaşında, hâkim. Gazetesinin ardından çıkmıyor.", person="turan"),
    ],
    reaction=turan("Benim evimde kahvaltı sekiz buçuktaydı. Tatilde bile. Kızımın tabağına hiç bakmamışım."),
    search=True))

# K6 · Çöp kutusu: yırtılmış konservatuvar mektubu
body = (rect(0, 0, 300, 400, '#7A6A52') + rect(0, 320, 300, 80, '#5B4836') + bin_(90, 200, 120, 140)
        + torn_letter(40, 90, ['İST. KONSERVATUVARI', 'Sayın Deniz Aksoy,', 'ön elemeyi geçtiniz.'], rot=-6))
FRAMES.append(dict(
    title="Çöp kutusu", date=D, photo=photo(body, ST, '', 'R1 K6 · yırtık mektup (110, 140)'),
    art=["..........", "##########", "##......##", "#.#....#.#", "#.##.##..#", "#...##...#", "#........#", "##########", "...#..#...", "..#....#.."],
    hotspots=[hs("gol.r1.letter", 110, 140, 52, "clue", "Yırtık mektup", "Konservatuvardan: \"Ön elemeyi geçtiniz.\" İkiye yırtılıp çöpe atılmış.")],
    reaction=turan("Onu ben yırttım. On yedi yaşında bir kız İstanbul'da tek başına ne yapacaktı? Onun iyiliği içindi."),
    search=True))

# K7 · Akşam: iskelenin ucunda sırtı dönük, dizlerini kucaklamış Deniz
body = (lake(230) + rect(110, 300, 190, 22, '#5A4430') + '<path d="M180 300 C176 270 184 250 200 248 C216 250 224 270 220 300 Z" fill="#7A8A9A"/>'
        + '<circle cx="200" cy="240" r="14" fill="#2A1E16"/>' + '<circle cx="150" cy="205" r="22" fill="#E8B070"/>')
FRAMES.append(dict(
    title="Akşam", date=D, photo=photo(body, ST, DUSK_DEFS, 'R1 K7 · Deniz iskelenin ucunda, sırtı dönük (200, 275)'),
    art=["....##....", "...####...", "...####...", "....##....", "..######..", ".########.", ".##.##.##.", "...####...", "..######..", "##########"],
    hotspots=[hs("gol.r1.alone", 200, 275, 36, "clue", "Yalnız", "Gün batımı. Deniz iskelenin ucunda, sırtı eve dönük.")],
    reaction=turan("Bu kareyi Elif çekmiş. Ben o akşam içeride haberleri izliyordum."),
    search=False))

# K8 · Kilit: dolabın üst rafında asma kilitli keman kutusu
body = (rect(0, 0, 300, 400, '#5A4636') + rect(20, 100, 260, 10, '#3B2E24') + rect(20, 260, 260, 10, '#3B2E24')
        + violin_case(50, 170, 200, 86) + rect(30, 290, 50, 70, '#6E5E47') + rect(200, 300, 60, 60, '#7A634B'))
FRAMES.append(dict(
    title="Kilit", date=D, photo=photo(body, ST, '', 'R1 K8 · keman kutusunda asma kilit (140, 213)'),
    art=["...####...", "..#....#..", "..#....#..", "..#....#..", ".########.", ".########.", ".###..###.", ".####.###.", ".########.", ".########."],
    hotspots=[hs("gol.r1.lock", 140, 210, 34, "clue", "Kilitli kutu", "Keman kutusunda pirinç bir asma kilit. Kutu dolabın en üst rafında.")],
    reaction=turan("Kemanı kilitledim. Okul başlayana kadar, dedim. Anahtarı ceketimin cebinde taşıdım."),
    search=True))

# K9 · Takvim: mutfak takviminde 16 Ağustos daire içinde
body = rect(0, 0, 300, 400, '#B8A486') + calendar(70, 90, 160, 170, circle=16) + rect(0, 330, 300, 70, '#7A634B')
FRAMES.append(dict(
    title="Takvim", date=D, photo=photo(body, ST, '', 'R1 K9 · takvimde 16 Ağustos (198, 210)'),
    art=["#.#....#.#", "##########", "#........#", "#.#.#.#..#", "#........#", "#.#.#..###", "#.....#..#", "#.#.#..###", "#........#", "##########"],
    hotspots=[hs("gol.r1.cal16", 150, 175, 60, "clue", "16 Ağustos", "Mutfak takviminde 16 Ağustos, Cuma, kırmızı kalemle daire içine alınmış.")],
    reaction=turan("Bu daireyi hiç görmedim. Ya da gördüm de sormadım."),
    search=True))

# K10 · Söz: iki kız serçe parmaklarını kenetlemiş; makine direkte, zamanlayıcıyla
body = (lake(210) + dock(320) + person('deniz', 100, 190, 0.8, 'smile') + person('elif', 200, 190, 0.8, 'smile')
        + '<path d="M128 270 Q150 250 172 270" stroke="#C7A98A" stroke-width="10" fill="none" stroke-linecap="round"/>')
FRAMES.append(dict(
    title="Söz", date=D, photo=photo(body, ST, DUSK_DEFS, 'R1 K10 · serçe parmak sözü (150, 262)'),
    art=[".##....##.", ".##....##.", "..#....#..", ".###..###.", "#.######.#", "..##..##..", "..##..##..", "..#....#..", "..#....#..", "##########"],
    hotspots=[hs("gol.r1.promise", 150, 262, 34, "clue", "Serçe parmak sözü", "Deniz ile Elif serçe parmaklarını kenetlemiş. Makine iskele direğinde, zamanlayıcıyla.")],
    reaction=turan("Bir şeye söz veriyorlar. Aynı evde yaşıyorduk; nasıl görmedim?"),
    search=False))

SCENES = {}

QUESTION = {
    "text": "Deniz o yaz neden mutsuzdu?",
    "options": [
        {"id": "elif", "text": "Elif'le arası bozuktu",
         "reply": turan("Hayır. Bak, her karede yan yana. Arası bozuk olan Elif değilmiş.")},
        {"id": "father", "text": "Babası hayallerini elinden almıştı",
         "reply": turan("Otuz yıl hâkimlik yaptım. İlk kez sanık sandalyesindeyim.")},
        {"id": "school", "text": "Okul bitti diye üzgündü",
         "reply": turan("Ben de kendime öyle demiştim. Kolay bir cevaptı.")},
    ],
    "truth": "father",
    "truthNote": "Rulo 2 gösterecek: Deniz o yaz bir çıkış yolu arıyordu.",
    "outro": [
        nar("İkinci rulonun etiketi: \"D & E · 2.\" Altına biri küçük harflerle eklemiş: \"gizli.\"", sfx="bag"),
        turan("İki gün sonra saçını kestirdi. Bağırdım. Ertesi akşama kadar konuşmadık."),
    ],
}

REEL = {"number": 1, "title": "Son yaz", "intro": "Torbadaki ilk rulo. Kutunun üstünde iki kızın el yazısı: \"D & E · 1.\""}
