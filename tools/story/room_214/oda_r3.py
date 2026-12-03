# Rulo 3 · Son gece — 14 Temmuz 1979, Cumartesi → 15 Temmuz, 03:10.
# Kapının altından gelen not, meydanda buluşma, geri itilen para, pencereyi gösteren parmak, not.
from lib214 import *

ST, D = ST3, D3
FRAMES = []

# K1 · Kahvaltı: Selma, çay, saat 09:15
body = (rect(0, 0, 300, 400, '#B8A486') + wall_clock(240, 60, 26, 9, 15) + person('selma', 130, 170, 0.95, 'smile')
        + rect(0, 290, 300, 110, '#E2D6BC') + tea_glass(200, 260, 1.1) + '<ellipse cx="90" cy="330" rx="44" ry="12" fill="#F1E8D6"/>')
FRAMES.append(dict(
    title="Kahvaltı", date=D, photo=photo(body, ST, '', 'R3 K1 · saat 09:15 (240, 60)'),
    art=["..........", "..######..", "...####...", "...####...", "....##....", "...####...", "..######..", "..######..", ".########.", ".........."],
    hotspots=[hs("r214.r3.t0915", 240, 60, 30, "time", "Kahvaltı", "Otelin lokantası, saat 09:15. Son sabahları.", tag="09:15")],
    reaction="Bu sabahı hatırlıyorum. Yusuf hiçbir şey yemedi. \"Midem bulanıyor\" dedi.",
    search=False))

# K2 · Çarşı: Selma eşarp deniyor; vitrinin camında şapkalı bir yansıma (8×8 · eşarp)
body = (rect(0, 0, 300, 400, '#8C7A5E') + window(20, 30, 260, 300, glass='#B8B49A', mullion=False) + hat_figure(240, 300, 120, '#4A443E')
        + person('selma', 120, 160, 0.9, 'laugh') + '<path d="M80 200 Q120 240 170 200 L176 270 L150 250 L130 290 Z" fill="#A8392E" opacity="0.85"/>' + glass_overlay())
FRAMES.append(dict(
    title="Çarşı", date=D, photo=photo(body, ST, '', 'R3 K2 · camda şapkalı yansıma (240, 220)'),
    art=["##....##", ".##..##.", "..####..", "...##...", "..####..", ".##..##.", "##....##", "#......#"],
    hotspots=[hs("r214.r3.reflection", 238, 220, 40, "clue", "Camdaki yansıma", "Vitrinin camında, Selma'nın arkasında şapkalı bir adamın yansıması.")],
    reaction="Bu kırmızı eşarbı Yusuf almıştı. Hâlâ dolabımda. Arkamdaki adamı hiç görmemişim.",
    search=True))

# K3 · Kapının altından: zarf "Yusuf Kaya'ya"
body = rect(0, 0, 300, 400, '#5A4636') + rect(0, 300, 300, 100, '#6E5A46') + rect(0, 296, 300, 6, '#F2D898') + envelope(80, 260, 150, 90, -8, 'Yusuf Kaya\'ya')
FRAMES.append(dict(
    title="Kapının altından", date=D, photo=photo(body, ST, '', 'R3 K3 · kapının altından zarf (154, 300)'),
    art=["..........", "##########", "##......##", "#.#....#.#", "#..#..#..#", "#...##...#", "#........#", "#........#", "##########", ".........."],
    hotspots=[hs("r214.r3.envelope", 154, 300, 44, "clue", "Kapının altından", "Biri 214'ün kapısının altından bir zarf atmış. Üstünde: \"Yusuf Kaya'ya.\"")],
    reaction="Akşam yemekten dönünce Yusuf ayakkabısını çıkarırken bir şey cebine soktu. Mendil sandım.",
    search=True))

# K4 · Not: "Bu gece saat ikide meydanda. Yalnız gel. — K."
body = rect(0, 0, 300, 400, '#6E5A46') + note(40, 90, 220, 190, ['Bu gece saat 2\'de', 'meydanda.', 'Yalnız gel.', '— K.'], rot=-3, size=26)
FRAMES.append(dict(
    title="Not", date=D, photo=photo(body, ST, '', 'R3 K4 · not: Bu gece 2\'de meydanda — K.'),
    art=[".########.", ".#......#.", ".#.#..#.#.", ".#.#.#..#.", ".#.##...#.", ".#.#.#..#.", ".#.#..#.#.", ".#......#.", ".########.", ".........."],
    hotspots=[hs("r214.r3.note", 150, 190, 46, "clue", "\"Yalnız gel\"", "\"Bu gece saat 2'de meydanda. Yalnız gel. — K.\" Yusuf notu fotoğraflayıp saklamış.")],
    reaction="Bu ağabeyimin el yazısı. \"K\"yi hep böyle, kuyruklu yazar. Bayram kartlarında hep görürdüm.",
    search=False))

# K5 · Selma uyuyor: komodinde saat 01:40, ay ışığı
body = rect(0, 0, 300, 400, '#2A2622') + window(190, 30, 90, 130, glass='#5E6470') + wall_clock(60, 170, 22, 1, 40, face='#C8BC9E') + bed(230, sleeper=True) + night(0.3)
FRAMES.append(dict(
    title="Uyuyor", date=D4, photo=photo(body, ST4, '', 'R3 K5 · Selma uyuyor, saat 01:40 (60, 170)'),
    art=["......##..", ".....##...", ".....##...", "......##..", "..........", "##........", "##.######.", "##########", "#........#", "#........#"],
    hotspots=[hs("r214.r3.t0140", 60, 170, 28, "time", "Son bakış", "Saat 01:40. Selma uyuyor. Yusuf onu son kez çekmiş.", tag="01:40")],
    reaction="Uyuyormuşum. Beni uyandırmamış. Bir şey söylemek istemiş olmalı… ya da söyleyememiş.",
    search=False))

# K6 · Meydan, 02:00: lambanın altında iki adam — makine balkon demirinde, zamanlayıcıyla
body = (sky() + square_night() + wall_clock(260, 60, 20, 2, 0, face='#C8BC9E') + streetlamp(110, 330, 230)
        + hat_figure(170, 330, 110) + figure(214, 330, 118, '#6E5A3E') + night(0.32))
FRAMES.append(dict(
    title="Meydan, 02:00", date=D4, photo=photo(body, ST4, NIGHT_DEFS + GLOW_DEFS, 'R3 K6 · iki adam lamba altında; saat 02:00 (260, 60)'),
    art=["..##....##", "..##....##", ".####..###", "######.###", "#.##.#.###", "..##...###", "..##...#.#", ".####..#.#", ".#..#..#.#", ".#..#..#.#"],
    hotspots=[
        hs("r214.r3.t0200", 260, 60, 26, "time", "Meydanda buluşma", "İstasyon saati 02:00. Lambanın altında iki adam.", tag="02:00"),
        hs("r214.r3.timer", 192, 270, 44, "clue", "Kareyi kim çekti?", "Adamlardan biri Yusuf. Makineyi balkonun demirine sabitleyip zamanlayıcıyla aşağı inmiş. Kendini de belgelemiş."),
    ],
    reaction="Yusuf kendini mi çekmiş? Biri bir gün görsün diye mi?",
    search=True))

# K7 · Zarf: Kemal para dolu bir zarf uzatıyor; Yusuf elini geri itiyor
body = (rect(0, 0, 300, 400, '#2A2622') + lamp(150, 10, 220, 0.5) + money(40, 210, 110, 50)
        + f'<path d="M0 260 C60 250 90 240 130 236" stroke="#2E2A26" stroke-width="40" stroke-linecap="round" fill="none"/>'
        + ring(70, 250, 9, 'K')
        + f'<path d="M300 220 C250 214 220 220 186 230" stroke="#6E5A3E" stroke-width="40" stroke-linecap="round" fill="none"/>'
        + f'<ellipse cx="176" cy="230" rx="22" ry="26" fill="{SKIN}"/>')
FRAMES.append(dict(
    title="Para", date=D4, photo=photo(body, ST4, GLOW_DEFS, 'R3 K7 · zarf uzatılıyor, el itiyor; yüzük (70, 242)'),
    art=["##########", "#.#....#.#", "#..####..#", "#.#.##.#.#", "#.#.##.#.#", "#..####..#", "#.#....#.#", "##########", "..........", ".........."],
    hotspots=[hs("r214.r3.money", 110, 220, 44, "clue", "Geri itilen para", "Mühür yüzüklü el bir deste para uzatıyor. Diğer el onu geri itiyor.")],
    reaction="Para… Beni satın almaya çalışmış. Yusuf almamış. Bak, eli geri itiyor.",
    search=False))

# K8 · Pencereyi gösteriyor: Kemal'in parmağı 214'ün penceresine uzanıyor
body = (sky() + hotel_front(mark_214=True, lit={(1, 3)}) + night(0.45)
        + f'<path d="M0 400 L40 330 L120 300" stroke="#2E2A26" stroke-width="34" stroke-linecap="round" fill="none"/>'
        + f'<path d="M120 300 L210 214" stroke="{SKIN}" stroke-width="10" stroke-linecap="round"/>')
FRAMES.append(dict(
    title="Pencere", date=D4, photo=photo(body, ST4, NIGHT_DEFS, 'R3 K8 · parmak 214\'ü gösteriyor (238, 186)'),
    art=["######....", "#.##.#....", "######....", "#.##.#....", "######..#.", ".......##.", "......###.", ".....####.", "....#####.", "....#####."],
    hotspots=[hs("r214.r3.point", 236, 186, 40, "clue", "Işığı yanan pencere", "Kemal'in parmağı otelin tek ışığı yanan penceresini gösteriyor: 214. Selma'nın uyuduğu oda.")],
    reaction="Beni gösteriyor. Ona ne dedi? \"Gitmezsen onu…\" Ne?",
    search=False))

# K9 · Masa, 03:10: Yusuf notu yazıyor; eli titriyor
body = (rect(0, 0, 300, 400, '#3E3228') + lamp(70, 60, 150, 0.55) + wall_clock(240, 70, 24, 3, 10)
        + rect(0, 250, 300, 150, '#5B4836') + note(70, 270, 160, 80, ['Beni arama.', 'Affet.'], rot=2, size=22)
        + f'<path d="M300 300 C260 300 240 310 214 318" stroke="#6E5A3E" stroke-width="30" stroke-linecap="round" fill="none"/>'
        + '<path d="M214 318 L190 300" stroke="#1C1714" stroke-width="4"/>')
FRAMES.append(dict(
    title="Not yazılıyor", date=D4, photo=photo(body, ST4, GLOW_DEFS, 'R3 K9 · saat 03:10 (240, 70); not yazılıyor'),
    art=["........##", ".......###", "......###.", ".....###..", "....###...", "...###....", "..###.....", "..##......", ".#........", "##########"],
    hotspots=[hs("r214.r3.t0310", 240, 70, 30, "time", "Not yazıldı", "Saat 03:10. \"Beni arama. Affet.\" Meydandan döndükten bir saat sonra.", tag="03:10")],
    reaction="Aynı kâğıt. Aynı not. Ama bak ellerine. Titriyor.",
    search=True))

# K10 · Alyans: uyuyan Selma'nın yastığında alyans
body = rect(0, 0, 300, 400, '#2A2622') + bed(200, sleeper=True, ring_on_pillow=True) + night(0.2)
FRAMES.append(dict(
    title="Alyans", date=D4, photo=photo(body, ST4, '', 'R3 K10 · yastıkta alyans (220, 216)'),
    art=["..........", "...####...", "..#....#..", ".#......#.", ".#......#.", "..#....#..", "...####...", "..........", "##########", "##########"],
    hotspots=[hs("r214.r3.ring", 220, 216, 30, "clue", "Alyans", "Yusuf alyansını Selma'nın yastığına bırakmış. Selma hâlâ uyuyor.")],
    reaction="Alyansı ben de yastıkta bulmuştum. Bırakıp gitti sandım. Bırakmak zorunda kalmış.",
    search=False))

SCENES = {
    7: {"eyebrow": "BUGÜN · AKŞAM", "title": "Tutanak", "lines": [
        nar("Selma, avukat yeğeninden 1979 tutanağının bir kopyasını almış.", sfx="folder"),
        nar("TUTANAK · 15 Temmuz 1979. Kayınbirader K. Uslu'nun beyanına göre Yusuf Kaya düğünden önce de evlilikten vazgeçmek istediğini söylemiştir. Şahsın kendi isteğiyle ayrıldığı kanaatine varılmıştır.", style="paper", sfx="newspaper"),
        selma("Polis Yusuf'u hiç aramamış. Çünkü ağabeyim \"Zaten gidecekti\" demiş."),
        selma("Yusuf bana bir kez bile vazgeçmekten söz etmedi. Bir kez bile."),
    ]},
}

QUESTION = {
    "text": "Yusuf o notu neden yazdı?",
    "options": [
        {"id": "money", "text": "Parayı kabul etti",
         "reply": selma("Hayır. Fotoğrafta zarfı geri itiyor. Para almadı.")},
        {"id": "protect", "text": "Selma'yı korumak için",
         "reply": selma("Kemal beni gösterdi. Ne dediyse benimle ilgiliydi. Yusuf beni korumak için gitti.")},
        {"id": "wanted", "text": "Gerçekten gitmek istiyordu",
         "reply": selma("Gitmek isteyen adam, uyuyan karısını fotoğraflamaz. Bunu artık biliyorum.")},
    ],
    "truth": "protect",
    "truthNote": "Rulo 4'teki aynadaki yazı ve 1986 mektubu gösterecek.",
    "outro": [
        nar("Son rulonun etiketi farklı. Yusuf'un değil, Nermin Hanım'ın yazısı: \"Makinede kalan film. 15 Temmuz 1979.\"", sfx="bag"),
        selma("Makine odada kalmıştı. İçindeki filmi hiç açmadan Nermin Hanım'a götürdüm. Bakmaya dayanamadım."),
    ],
}

REEL = {"number": 3, "title": "Son gece", "intro": "Etikette, aceleyle: \"Balayı · 3.\" 14 Temmuz, Cumartesi. Son gün."}
