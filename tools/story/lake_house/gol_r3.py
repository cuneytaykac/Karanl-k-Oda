# Rulo 3 · Göl — 15 Ağustos gecesi, 16 Ağustos şafağı. Film makinede ıslanmış.
# Turan Bey K5'ten sonra dükkândan çıkar; son kareleri oyuncu tek başına görür.
from liblake import *

FRAMES = []

# K1 · Son akşam: Deniz babasına gülümsüyor, saat 20:00
body = (rect(0, 0, 300, 400, '#5A4636') + wall_clock(240, 60, 26, 20, 0) + person('turan', 80, 180, 0.8, 'smile')
        + person('deniz_short', 220, 190, 0.8, 'smile') + rect(0, 290, 300, 110, '#E2D6BC')
        + '<rect x="145" y="240" width="10" height="50" fill="#F1E8D6"/><circle cx="150" cy="234" r="6" fill="#F6C860"/>')
FRAMES.append(dict(
    title="Son akşam", date=D3, photo=photo(body, ST3, '', 'R3 K1 · saat 20:00 (240, 60); baba-kız masada'),
    art=["....#.....", "...###....", "....#.....", "...###....", "...###....", "...###....", "...###....", "##########", "#........#", "##########"],
    hotspots=[hs("gol.r3.t2000", 240, 60, 30, "time", "Son akşam", "Akşam yemeği, saat 20:00. Deniz babasına gülümsüyor.", tag="20:00")],
    reaction=turan("O akşam özür diledi. Saçı için. Barıştık sandım."),
    search=False))

# K2 · Uyuyan baba: koltukta Turan Bey, üstünde battaniye, saat 23:40
body = (rect(0, 0, 300, 400, '#3E3228') + lamp(250, 60, 130, 0.45) + wall_clock(60, 60, 24, 23, 40)
        + armchair(60, 170, 1.0) + person('turan', 150, 190, 0.75, 'down') + blanket(70, 250, 160, 90) + night(0.25))
FRAMES.append(dict(
    title="Uyuyan baba", date=D3, photo=photo(body, ST3, GLOW_DEFS, 'R3 K2 · Turan Bey koltukta uyuyor; saat 23:40 (60, 60)'),
    art=["..........", "..######..", ".#......#.", ".#......#.", "##########", "##.####.##", "##......##", "##########", "#.#....#.#", "#........#"],
    hotspots=[
        hs("gol.r3.t2340", 60, 60, 28, "time", "Turan Bey uyuyor", "Saat 23:40. Koltukta uyuyakalmış; üstüne bir battaniye örtülmüş.", tag="23:40"),
        hs("gol.r3.blanket", 150, 290, 40, "clue", "Battaniye", "Battaniye özenle örtülmüş, kenarları koltuğa sıkıştırılmış."),
    ],
    reaction=turan("Beni uyurken çekmiş. Sabah üstümde bir battaniye vardı. Kimin örttüğünü hiç düşünmedim."),
    search=True))

# K3 · Boş kutu: kilit açık, keman yok; yanında küçük anahtar
body = (rect(0, 0, 300, 400, '#5A4636') + rect(0, 300, 300, 100, '#3B2E24') + violin_case(50, 170, 200, 86, open_=True, lock=False, empty=True)
        + '<path d="M131 150 v-10 a9 9 0 0 1 18 0" stroke="#B9A27A" stroke-width="4" fill="none"/><rect x="127" y="150" width="26" height="22" rx="3" fill="#C9A34E"/>'
        + key_small(190, 290, 1.2) + night(0.2))
FRAMES.append(dict(
    title="Boş kutu", date=D3, photo=photo(body, ST3, '', 'R3 K3 · açık kilit (140, 160), boş kutu, anahtar (210, 290)'),
    art=["...####...", "..#....#..", "..#.......", "..#.......", ".########.", ".#......#.", ".#......#.", ".#......#.", ".#......#.", ".########."],
    hotspots=[hs("gol.r3.key", 200, 285, 36, "clue", "Açık kilit", "Kilit açık, kutu boş. Yanında küçük pirinç bir anahtar.")],
    reaction=turan("Anahtarı ceketimden almış, sonra geri koymuş. O kutuyu otuz yıl hiç açmadım. Boş olduğunu bilmiyordum."),
    search=True))

# K4 · Kayık: ay ışığında gölün ortasına sürüklenen boş kayık
body = lake(210, far='#1E2026') + moon(220, 80) + rowboat(150, 280, 0.8, oars=False) + dock(360, 0, 120)
FRAMES.append(dict(
    title="Kayık", date=D3, photo=photo(body, ST3, NIGHT_DEFS + GLOW_DEFS, 'R3 K4 · boş kayık (150, 290)'),
    art=["......##..", ".....####.", "......##..", "#.........", "#........#", "##########", ".########.", "..######..", "..........", "#.#.#.#.#."],
    hotspots=[hs("gol.r3.boat", 150, 290, 50, "clue", "Boş kayık", "Kayık gölün ortasına doğru sürükleniyor. İçinde kimse yok, kürekler yok.")],
    reaction=turan("Kayığı onlar itmiş. Boş. Herkes düştü sandı. Ben de."),
    search=False))

# K5 · Havlu: iskelede özenle katlanmış havlu, yanında sandaletler
body = (lake(160, far='#1E2026') + dock(250) + rect(0, 272, 300, 128, '#2A2622') + towel(60, 220, 120, 34) + night(0.3))
FRAMES.append(dict(
    title="Havlu", date=D3, photo=photo(body, ST3, NIGHT_DEFS, 'R3 K5 · katlanmış havlu (120, 237)'),
    art=["..........", "..........", "##########", "#........#", "##########", "#........#", "##########", "..........", "..##..##..", ".###.###.."],
    hotspots=[hs("gol.r3.towel", 120, 237, 44, "clue", "Katlanmış havlu", "İskelede dört köşe katlanmış bir havlu. Yanında sandaletler, yan yana.")],
    reaction=turan("Jandarma \"yüzmeye girmiş\" dedi. Bir şeyi kimseye söylemedim: Deniz havlusunu hayatında bir kez katlamadı."),
    search=False))

# K6 · Karanlıkta: kara suda karşıya ilerleyen bir baş; Elif'in saati 04:50
body = (lake(150, far='#1E2026') + moon(60, 60, 12) + '<circle cx="170" cy="230" r="8" fill="#0E0C0A"/>'
        + '<path d="M150 236 q10 -6 20 0 q10 6 20 0" stroke="#8C9096" stroke-width="2" fill="none"/>'
        + rect(30, 300, 110, 70, '#C7A98A', 'rx="30"') + '<rect x="70" y="300" width="40" height="34" rx="6" fill="#2A221B"/>'
        + '<text x="90" y="323" text-anchor="middle" font-family="JetBrainsMono" font-size="12" font-weight="700" fill="#8EE08A">04:50</text>')
FRAMES.append(dict(
    title="Karanlıkta", date=D4, photo=photo(body, ST4, NIGHT_DEFS + GLOW_DEFS, 'R3 K6 · suda bir baş (170, 230); saat 04:50 (90, 318)'),
    art=["..........", "....##....", "...####...", "....##....", "......#...", ".##.#..##.", "#..#..#..#", "....##....", "..........", "#.#.#.#.#."],
    hotspots=[
        hs("gol.r3.t0450", 90, 318, 30, "time", "Karanlıkta biri", "Elif'in saati 04:50. Kara suda bir baş, karşı kıyıya doğru.", tag="04:50"),
        hs("gol.r3.swim", 170, 230, 28, "clue", "Yüzen", "Karşı kıyıya doğru ilerliyor. Elif kıyıdan çekmiş."),
    ],
    reaction=nar("Turan Bey'in sandalyesi boş. Karanlık suda bir baş, karşıya doğru ilerliyor."),
    search=True))

# K7 · Karşı kıyı: şafak; battaniyeye sarılmış, sırtında çanta
body = (lake(170) + shore(250, '#6E6A4E') + reeds(0, 300, 260) + figure(170, 340, 120, '#7A8A5E')
        + rect(185, 250, 30, 46, '#5E6A4E', 'rx="8"'))
FRAMES.append(dict(
    title="Karşı kıyı", date=D4, photo=photo(body, ST4, DAWN_DEFS, 'R3 K7 · battaniyeli kız (175, 280)'),
    art=["....##....", "...####...", "....##....", "..######..", ".#######..", ".########.", "..######..", "..##..##..", ".##....##.", "##########"],
    hotspots=[hs("gol.r3.shore", 175, 285, 44, "person", "Kıyıdaki kız", "Battaniyeye sarılmış, titriyor. Sırtında kayıkhanedeki çanta.", person="deniz")],
    reaction=nar("Karşı kıyı. Battaniyeye sarılmış, titreyen bir kız. Sırtında çanta."),
    search=False))

# K8 · Otobüs: 05:30, durakta İzmir otobüsü
body = (rect(0, 0, 300, 400, 'url(#sky)') + rect(0, 280, 300, 120, '#7A6A52') + bus(20, 170, 1.0) + bus_stop(270, 290, 140)
        + rect(-20, 345, 110, 32, '#C7A98A', 'rx="16"') + wristwatch(60, 360, 22, 5, 30))
FRAMES.append(dict(
    title="Otobüs", date=D4, photo=photo(body, ST4, DAWN_DEFS, 'R3 K8 · otobüs, saat 05:30 (60, 360)'),
    art=["..........", "##########", "#.##.##.##", "#.##.##.##", "##########", "##########", "#.##...#.#", "##########", ".##....##.", ".##....##."],
    hotspots=[hs("gol.r3.bus", 60, 355, 30, "time", "05:30 otobüsü", "Durakta İzmir otobüsü. Elif'in saatinde 05:30.", tag="05:30")],
    reaction=nar("Biletteki saat. Biletteki otobüs."),
    search=True))

# K9 · Camdaki el: kısa saçlı kız otobüs camından el sallıyor; kucağında keman kutusu
body = (rect(0, 0, 300, 400, '#C8A24A') + rect(30, 60, 240, 220, '#4E5456', 'rx="10"') + person('deniz_short', 150, 160, 1.0, 'cry')
        + '<path d="M210 220 l20 -70" stroke="#C7A98A" stroke-width="16" stroke-linecap="round"/><circle cx="232" cy="142" r="14" fill="#C7A98A"/>'
        + glass_overlay(30, 60, 240, 220) + rect(0, 300, 300, 18, '#8A3A2E'))
FRAMES.append(dict(
    title="Camdaki el", date=D4, photo=photo(body, ST4, '', 'R3 K9 · Deniz otobüs camında el sallıyor (150, 160)'),
    art=["..........", "##########", "#...##...#", "#..####..#", "#...##...#", "#..####.##", "#.######.#", "##########", "#.##..##.#", "##########"],
    hotspots=[hs("gol.r3.wave", 150, 165, 50, "person", "Deniz Aksoy", "Otobüs camının ardında kısa saçlı bir kız. Ağlıyor, el sallıyor.", person="deniz")],
    reaction=nar("Kısa saçlı bir kız camın ardından el sallıyor. Ağlıyor."),
    search=False))

# K10 · Elif: makineyi kendine çevirmiş; ağlıyor ve gülüyor
body = lake(240) + person('elif', 150, 170, 1.2, 'cry') + dock(360)
FRAMES.append(dict(
    title="Elif", date=D4, photo=photo(body, ST4, DAWN_DEFS, 'R3 K10 · Elif kendini çekmiş'),
    art=[".##.....#.", "..#....#..", "..######..", ".##....##.", "##..##..##", "##.#..#.##", "##..##..##", ".##....##.", "..######..", ".........."],
    hotspots=[hs("gol.r3.elif", 150, 170, 50, "person", "Elif Tan", "Makineyi kendine çevirmiş. Rulonun son karesi.", person="elif")],
    reaction=nar("Son kare Elif'in. Makineyi kendine çevirmiş. Ağlıyor ve gülüyor."),
    search=False))

SCENES = {
    5: {"eyebrow": "BUGÜN · DÜKKÂNDA", "title": "Mola", "lines": [
        nar("Turan Bey'in eli titriyor. Bastonuna dayanıp kalkıyor."),
        turan("Kalbim. Bugünlük bu kadar. Yarın sabah gelirim."),
        turan("Siz devam edin. Ama bana söylemeden önce iyice bakın. Yanlış bir umut istemiyorum."),
        nar("Zil çalıyor, kapı kapanıyor. Karanlık odada yalnızsın.", sfx="doorbell"),
    ]},
}

QUESTION = {
    "text": "Deniz'e ne oldu?",
    "options": [
        {"id": "drowned", "text": "Gölde boğuldu",
         "reply": nar("Boğulan biri 05:30 İzmir otobüsüne binmez.")},
        {"id": "ran", "text": "Elif'in yardımıyla kaçtı",
         "reply": nar("Gölü yüzerek geçti. Elif çantayı kayıkla karşıya taşıdı, sonra kayığı boş bıraktı.")},
        {"id": "taken", "text": "Babası onu uzaklaştırdı",
         "reply": nar("Babası o saatte koltuğunda uyuyordu. Battaniyesini Deniz örtmüştü.")},
    ],
    "truth": "ran",
    "truthNote": "Deniz yaşıyor. Bunu şimdi bir tek sen biliyorsun.",
    "outro": [
        nar("Torbanın dibinde, naylona sarılmış küçük bir kâğıt.", sfx="letter"),
        nar("Nermin Abla, bu filmleri saklayın. Turan Bey görürse onu bulur, geri getirir; Deniz daha on yedi yaşında. Bir gün kendisi gelip alır. Gelmezse kimse almasın. — Elif", style="letter"),
        nar("Deniz hiç gelmedi. Elif de."),
    ],
}

REEL = {"number": 3, "title": "Göl", "intro": "\"15 Ağustos.\" Son rulo. Film makinede ıslanmış; kenarlarında su izleri."}

FINALE = {
    "eyebrow": "SON KARAR",
    "intro": [
        nar("Ertesi sabah Turan Bey geliyor. Bastonunu tezgâha dayıyor.", sfx="doorbell"),
        turan("Bitti mi?"),
        turan("Bir şey soracağım. Hâkim olarak değil, baba olarak."),
        turan("Yaşıyor mu?"),
    ],
    "question": "Son kareleri Turan Bey'e gösterecek misin?",
    "hint": "Deniz otuz yıl hiç aramadı. Bu onun seçimi mi, korkusu mu, bilmiyorsun.",
    "options": [
        {"id": "show", "text": "Son kareleri göster", "detail": "Ölmeden bilmeye hakkı var. Ama Deniz'in otuz yıllık sessizliğini sen bozacaksın.",
         "ending": [
             nar("Turan Bey otobüs karesine uzun uzun bakıyor. Parmağıyla camdaki ele dokunuyor."),
             turan("Saçını kestirmiş. Yakışmış."),
             nar("Gülüyor. Sonra gülüşü değişiyor."),
             turan("Nerede olduğunu sormayacağım. Aramayacağım da. Otuz yıl önce yapmam gereken buydu."),
             nar("Cebinden küçük pirinç bir anahtar çıkarıp bir zarfa koyuyor. Zarfın üstüne bir şey yazıyor.", sfx="letter"),
             nar("Deniz, kemanının anahtarı. Otuz yıl cebimde taşıdım; kutu çoktan boşmuş. Sen haklıydın. — Baban", style="letter"),
             turan("Bir gün gelirse."),
             photo_line("end_envelope", "Teslim edilmeyenler rafında yeni bir zarf. Bu kez sen bekliyorsun."),
         ]},
        {"id": "keep", "text": "Gösterme", "detail": "Deniz'in seçtiği hayatı koru. Ama ölmek üzere olan bir babaya yalan söyleyeceksin.",
         "ending": [
             nar("\"Filmde başka bir şey yok\" diyorsun. \"Üzgünüm.\""),
             nar("Turan Bey uzun süre susuyor. Sonra şapkasını alıyor."),
             turan("O sabah iskelede havlusu katlıydı. Size söylemiştim."),
             turan("Otuz yıl o havluya bakıp umut ettim. Umudumu elimden almadınız. Teşekkür ederim."),
             nar("Kapı kapanıyor. Yalan söylediğini biliyordu. Belki de bunu istedi."),
             photo_line("end_towel", "Katlanmış bir havlu. Otuz yıllık bir umut."),
         ]},
    ],
    "epilogue": [
        nar("O gece dükkânda radyo açık. Bir keman konseri çalıyor."),
        nar("Konser bitince spiker solistin adını söylüyor: \"İzmir'den, Deniz Tan.\""),
        nar("Tan. Elif'in soyadı."),
        photo_line("end_radio", "Radyoda bir keman. Bir borç daha ödendi."),
    ],
}

# ---- Kapanış fotoğrafları
ENDING_PHOTOS = {}

body = (rect(0, 0, 300, 400, '#3E3228') + rect(10, 150, 280, 10, '#4A3B2E') + rect(10, 300, 280, 10, '#4A3B2E')
        + envelope(80, 190, 140, 90, -4, 'Deniz\'e') + key_small(200, 120, 1.0) + lamp(240, 30, 140, 0.4))
ENDING_PHOTOS['end_envelope'] = photo(body, "'26 8 16", GLOW_DEFS, 'Kapanış · rafta zarf')

body = (lake(150) + dock(250) + rect(0, 272, 300, 128, '#5A4430') + towel(80, 220, 120, 34))
ENDING_PHOTOS['end_towel'] = photo(body, "'96 8 16", DAWN_DEFS, 'Kapanış · katlanmış havlu')

body = (rect(0, 0, 300, 400, '#3E3228') + lamp(150, 40, 160, 0.5) + rect(0, 280, 300, 120, '#5B4836')
        + radio(60, 220, 1.6) + violin(240, 220, 0.4, 20) + night(0.15))
ENDING_PHOTOS['end_radio'] = photo(body, "'26 8 20", GLOW_DEFS, 'Kapanış · radyo')
