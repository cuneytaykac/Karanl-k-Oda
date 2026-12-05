# Rulo 4 · Aynadaki yazı — 15 Temmuz 1979, Pazar. Makinede kalan film.
# K1–K7: Yusuf'un son kareleri (bilerek bırakılmış mesaj). K8–K10: Selma'nın sabah çektikleri.
from lib214 import *

ST, D = ST4, D4
FRAMES = []

# K1 · Valiz: kapının yanında, saat 05:20
body = rect(0, 0, 300, 400, '#4A3E34') + wall_clock(230, 70, 26, 5, 20) + rect(0, 320, 300, 80, '#3A2E24') + door(20, 40, 110, 280) + suitcase(130, 240, 150, 90)
FRAMES.append(dict(
    title="Valiz", date=D, photo=photo(body, ST, '', 'R4 K1 · valiz, saat 05:20 (230, 70)'),
    art=["...####...", "...#..#...", "##########", "#........#", "#.##..##.#", "##########", "#........#", "#........#", "##########", ".#......#."],
    hotspots=[hs("r214.r4.t0520", 230, 70, 30, "time", "Valiz hazır", "Saat 05:20. Yusuf'un valizi kapının yanında, kapalı.", tag="05:20")],
    reaction="Bu kareleri hiç görmedim. Makinedeki son film bu. Banyo ettiğin ilk kişi sensin.",
    search=False))

# K2 · Kapının altı: koridordan iki ayağın gölgesi
body = (rect(0, 0, 300, 400, '#3E3228') + door(60, 30, 180, 300) + rect(0, 335, 300, 65, '#2E2620')
        + '<path d="M120 335 h22 l-6 6 h-10 z M158 335 h22 l-6 6 h-10 z" fill="#14100D"/>' + night(0.25))
FRAMES.append(dict(
    title="Kapının altı", date=D, photo=photo(body, ST, '', 'R4 K2 · kapı altında iki gölge (150, 338)'),
    art=[".########.", ".#......#.", ".#......#.", ".#......#.", ".#.....##.", ".#......#.", ".#......#.", ".#......#.", ".########.", "##########"],
    hotspots=[hs("r214.r4.shadow", 150, 334, 34, "clue", "Kapıda biri", "Kapının altındaki ışık çizgisini iki ayak kesiyor. Koridorda biri bekliyor.")],
    reaction="Kapının önünde beklemiş. Ben içeride uyurken.",
    search=False))

# K3 · Bekleyen araba: pencereden meydan, motor çalışıyor; istasyon saati 05:40
body = (sky() + rect(0, 150, 300, 250, '#4A443E') + wall_clock(60, 80, 22, 5, 40, face='#C8BC9E')
        + sedan(40, 320, 0.8) + ''.join(f'<circle cx="{20+i*8}" cy="{312-i*6}" r="{6+i*2}" fill="#C8BC9E" opacity="{0.5-i*0.08:.2f}"/>' for i in range(5))
        + glass_overlay())
FRAMES.append(dict(
    title="Bekleyen araba", date=D, photo=photo(body, ST, SKY_DEFS, 'R4 K3 · saat 05:40 (60, 80); arabanın egzozu'),
    art=["..........", "...####...", "..######..", ".########.", "##########", "##########", ".##....##.", "#.......#.", "..........", ".........."],
    hotspots=[
        hs("r214.r4.t0540", 60, 80, 28, "time", "Motor çalışıyor", "İstasyon saati 05:40. Koyu arabanın egzozundan duman çıkıyor; şoför yerinde biri var.", tag="05:40"),
        hs("r214.r4.car", 150, 270, 44, "clue", "Aynı araba", "İstanbul plakalı koyu araba. Üç gündür meydandaydı; bu sabah kapıya yanaşmış."),
    ],
    reaction="Yusuf'u trene bindirmediler. Arabaya bindirdiler.",
    search=True))

# K4 · Buğu: banyo aynası, sıcak su açık, ayna buğulanıyor (6×6 · ayna)
body = rect(0, 0, 300, 400, '#8C9490') + mirror(50, 50, 200, 260, fog=0.55) + rect(0, 340, 300, 60, '#E2E2DC') + '<path d="M120 340 q30 -50 60 0" fill="#B8C0BC"/>'
FRAMES.append(dict(
    title="Buğu", date=D, photo=photo(body, ST, '', 'R4 K4 · buğulu ayna'),
    art=[".####.", "#....#", "#.##.#", "#.##.#", "#....#", ".####."],
    hotspots=[hs("r214.r4.fog", 150, 180, 44, "clue", "Buğu", "Yusuf banyoda sıcak suyu açmış. Ayna buğulanmış. Neden fotoğraflamış?")],
    reaction="Banyonun aynası. Neden aynayı çeksin ki?",
    search=False))

# K5 · Aynadaki yazı: "SELMA, GİTMEDİM."
body = rect(0, 0, 300, 400, '#8C9490') + mirror(30, 40, 240, 300, fog=0.6, lines=('SELMA,', 'GİTMEDİM.'), size=34)
FRAMES.append(dict(
    title="Aynadaki yazı", date=D, photo=photo(body, ST, '', 'R4 K5 · aynada parmakla: SELMA, GİTMEDİM.'),
    art=["..######..", ".########.", ".##.......", ".##.......", ".#######..", "..#######.", ".......##.", ".......##.", ".########.", "..######.."],
    hotspots=[hs("r214.r4.words1", 150, 170, 50, "clue", "\"Selma, gitmedim.\"", "Buğulu aynaya parmakla yazılmış. Birkaç dakika sonra silinecek bir yazı. Onu yalnızca film gördü.")],
    reaction="\"Selma, gitmedim.\" Kırk yedi yıl… Kırk yedi yıl bu cümle bir rulonun içinde bekledi.",
    search=True))

# K6 · "GÖTÜRÜLDÜM. — Y." ve aynada makineyi tutan Yusuf'un silik yansıması
body = (rect(0, 0, 300, 400, '#8C9490') + mirror(30, 40, 240, 300, fog=0.0)
        + person('yusuf', 150, 230, 0.9, 'down') + '<rect x="122" y="250" width="56" height="34" rx="4" fill="#1C1714"/><circle cx="150" cy="267" r="11" fill="#5A524A"/>'
        + rect(30, 40, 240, 300, '#E2E2DC', 'opacity="0.55"')
        + '<text x="150" y="110" text-anchor="middle" font-family="Caveat" font-size="30" fill="#6E7A7C">GÖTÜRÜLDÜM.</text>'
        + '<text x="210" y="150" text-anchor="middle" font-family="Caveat" font-size="30" fill="#6E7A7C">— Y.</text>')
FRAMES.append(dict(
    title="Götürüldüm", date=D, photo=photo(body, ST, '', 'R4 K6 · GÖTÜRÜLDÜM. — Y.; aynada Yusuf'),
    art=["##......##", ".##....##.", "..##..##..", "...####...", "....##....", "....##....", "....##....", "....##....", "....##....", "...####..."],
    hotspots=[
        hs("r214.r4.words2", 150, 110, 46, "clue", "\"Götürüldüm.\"", "Yazının devamı: \"Götürüldüm. — Y.\" Gitmedi; götürüldü."),
        hs("r214.r4.reflection", 150, 260, 40, "person", "Aynadaki Yusuf", "Buğunun ardında, makineyi göğsünde tutan Yusuf'un silik yansıması. Son portresi.", person="yusuf"),
    ],
    reaction="Bunu bana bırakmış. Ben de filmi açmadan bir dolaba bıraktım.",
    search=True))

# K7 · Son kare: komodinde makine, yanında saat 05:55; yastıkta alyans
body = rect(0, 0, 300, 400, '#2E2620') + bed(240, sleeper=True, ring_on_pillow=True) + rect(10, 150, 110, 90, '#5B4836') + wall_clock(60, 120, 22, 5, 55, face='#C8BC9E') + night(0.2)
FRAMES.append(dict(
    title="Son kare", date=D, photo=photo(body, ST, '', 'R4 K7 · saat 05:55 (60, 120); yastıkta alyans'),
    art=["..######..", ".#......#.", "#...#....#", "#...#....#", "#...####.#", "#........#", ".#......#.", "..######..", ".##....##.", ".........."],
    hotspots=[hs("r214.r4.t0555", 60, 120, 28, "time", "Yusuf'un son karesi", "Komodindeki saat 05:55. Yusuf makineyi buraya bırakıp çıkmış.", tag="05:55")],
    reaction="Makineyi bilerek bırakmış. Göreceğimi sanmış. Ben bakmadım.",
    search=False))

# K8 · Boş oda, 07:10: Selma'nın çektiği ilk kare — boş yatak, not
body = rect(0, 0, 300, 400, '#8C7A5E') + window(180, 30, 100, 140, glass='#E9DFC9') + wall_clock(60, 90, 24, 7, 10) + bed(220, empty=True) + note(110, 270, 90, 50, ['Beni arama.'], rot=6, size=16)
FRAMES.append(dict(
    title="Boş oda", date=D, photo=photo(body, ST, '', 'R4 K8 · saat 07:10 (60, 90); boş yatak, not'),
    art=["##........", "##..####..", "##.######.", "##########", "##########", "#........#", "#........#", "..........", "..........", ".........."],
    hotspots=[hs("r214.r4.t0710", 60, 90, 30, "time", "Selma uyandı", "Saat 07:10. Boş yatak, yastıkta not. Bu kareyi Selma çekmiş.", tag="07:10")],
    reaction="Bunu ben mi çektim? …Evet. Neden çektiğimi bilmiyorum. Belki inanmak için.",
    search=False))

# K9 · Telefon, 07:30: resepsiyon, Selma İstanbul'u arıyor
body = rect(0, 0, 300, 400, '#8C7A5E') + wall_clock(220, 70, 28, 7, 30) + rect(0, 250, 300, 150, '#5B4836') + rect(0, 240, 300, 14, '#7A634B') + phone(80, 170, 1.1)
FRAMES.append(dict(
    title="Telefon", date=D, photo=photo(body, ST, '', 'R4 K9 · resepsiyon saati 07:30 (220, 70)'),
    art=["##########", "##......##", "###....###", "...####...", "..######..", ".##.##.##.", ".########.", ".##.##.##.", ".########.", ".........."],
    hotspots=[hs("r214.r4.t0730", 220, 70, 30, "time", "İstanbul'u aradı", "Resepsiyondaki saat 07:30. Selma İstanbul'daki eve telefon ediyor.", tag="07:30")],
    reaction="Eve, İstanbul'a telefon ettim. Yengem açtı. \"Kemal'e haber veririm, hemen yola çıkar\" dedi.",
    search=False))

# K10 · Ağabey, 09:00: otelin kapısında Kemal, şapkası elinde
body = (rect(0, 0, 300, 400, '#B8A486') + wall_clock(240, 60, 24, 9, 0) + rect(40, 60, 160, 300, '#4A3B2E', f'stroke="{INK}" stroke-width="4"')
        + person('kemal_bare', 120, 170, 0.95, 'flat')
        + hat(200, 300, 26))
FRAMES.append(dict(
    title="Ağabey", date=D, photo=photo(body, ST, '', 'R4 K10 · saat 09:00 (240, 60); Kemal kapıda'),
    art=["..........", "...####...", "...####...", "...####...", ".########.", "##########", "..........", "...##.....", "..####....", "..####...."],
    hotspots=[
        hs("r214.r4.t0900", 240, 60, 28, "time", "Kemal geldi", "Otelin saati 09:00. Kemal kapıda.", tag="09:00"),
        hs("r214.r4.twohours", 120, 180, 44, "clue", "İstanbul'dan bir buçuk saatte", "Selma 07:30'da İstanbul'u aradı. Kemal 09:00'da kapıda. İstanbul'dan buraya arabayla en az altı saat."),
    ],
    reaction="Bir buçuk saatte gelmiş. İstanbul'dan. Kırk yedi yıl bunu bir kez bile düşünmedim.",
    search=True))

SCENES = {
    8: {"eyebrow": "BUGÜN · DÜKKÂNDA", "title": "Alyans", "lines": [
        nar("Selma avucunu açıyor: incecik bir altın yüzük."),
        selma("Yastıkta bulduğum alyans. İçinde tarih yazılı: 9 Temmuz 1979."),
        selma("Kırk yedi yıl takamadım. Atamadım da."),
        selma("Son kareleri ben çekmişim. Unutmuşum bile. Devam et; o sabahı bir kez de senin gözünle göreyim."),
    ]},
}

QUESTION = {
    "text": "Yusuf makineyi neden odada bıraktı?",
    "options": [
        {"id": "forgot", "text": "Aceleyle unuttu",
         "reply": selma("Aynaya yazıp fotoğrafını çeken adam makinesini unutmaz. Bıraktı.")},
        {"id": "message", "text": "Selma'ya mesaj bırakmak için",
         "reply": selma("Bana söyleyemediğini filme söyledi. Ben de o filmi kırk yedi yıl açmadım.")},
        {"id": "kemal", "text": "Kemal almasın diye",
         "reply": selma("Belki o da. Ama aynaya \"Selma\" yazmış. Bana yazmış.")},
    ],
    "truth": "message",
    "truthNote": "Aynadaki yazı yalnızca filmde kaldı.",
    "outro": [
        nar("Selma fotoğrafları çantasına koymadan gidiyor. \"Yarın\" diyor yalnızca."),
        nar("Torbayı katlarken dibinde bir şey hışırdıyor: pulu solmuş bir zarf. Damga: İzmir, 1986.", sfx="letter"),
        nar("Nermin Hanım, 1979 Temmuzunda Palas Otel'den size bir film gelmiş olmalı. Lütfen onu Selma'ya ulaştırın. Ben gitmedim; götürüldüm. Kemal beni o sabah arabasıyla İzmir'e bıraktı. \"Dönersen seni hırsızlıkla ihbar ederim, kardeşimi de İstanbul'a kapatırım\" dedi. Bir yıl sonra döndüm; kapıda o karşıladı: \"Selma seni görmek istemiyor.\" Mektuplarım geri geldi. Belki fotoğraflar söyler. — Yusuf Kaya", style="letter"),
        nar("Zarfın arkasında bir adres. Ve Nermin Hanım'ın kurşun kalemle düştüğü not: \"Selma Hanım'a üç kez yazdım.\""),
    ],
}

REEL = {"number": 4, "title": "Aynadaki yazı", "intro": "Nermin Hanım'ın etiketi: \"Makinede kalan film. 15 Temmuz 1979.\" Torbadaki son rulo."}

FINALE = {
    "eyebrow": "SON KARAR",
    "intro": [
        nar("Ertesi sabah Selma geliyor. Fotoğraflar tezgâhta. Mektup senin cebinde.", sfx="doorbell"),
        selma("Kemal yan evde oturuyor. Kırk yedi yıl her bayram elini öptüm."),
        selma("Bir şey daha var mı? Yüzünden anlıyorum, bir şey daha var."),
    ],
    "question": "Yusuf'un mektubunu Selma'ya verecek misin?",
    "hint": "Doğru cevabı yok. Adres kırk yıllık; kapıda ne çıkacağını bilmiyorsun.",
    "options": [
        {"id": "letter", "text": "Mektubu da ver", "detail": "Her şeyi bilsin. Adres eski; kapıda ne bulacağını kimse bilmiyor.",
         "ending": [
             nar("Selma mektubu iki kez okuyor. Sonra katlayıp alyansın yanına koyuyor."),
             nar("Bir hafta sonra telefon çalıyor. Selma İzmir'den arıyor; sesi sakin.", sfx="phone"),
             selma("Adres eski bir apartmanmış. Kapıyı komşusu açtı. Yusuf Hoca yedi yıl önce ölmüş."),
             selma("Hiç evlenmemiş. Mahallenin çocuklarına parasız ders verirmiş."),
             nar("Komşu Selma'ya bir teneke kutu vermiş. Kapağında Yusuf'un yazısı: \"Selma diye biri gelirse.\""),
             nar("Kutuda kırk mektup var. Her yıl 15 Temmuz'da bir tane. Hiçbiri postalanmamış."),
             nar("Selma, bu yıl da gelmedin. Belki fotoğraflar hâlâ banyo edilmedi. Ben beklerim. — Y.", style="letter"),
             photo_line("end_grave", "İzmir. Bir mezar taşı, bir avuç papatya."),
             selma("Dönüşte Kemal'in kapısını çaldım. Hiçbir şey demedim. Aynanın fotoğrafını eline verdim ve çıktım."),
             selma("Kırk yedi yıl ona kızdım. Meğer o da beni bekliyormuş."),
         ]},
        {"id": "photos", "text": "Sadece fotoğrafları ver", "detail": "Sevildiğini bilsin. Kırk yedi yıllık yarayı bir adresle yeniden açma.",
         "ending": [
             nar("Selma fotoğrafları alıyor. Aynadaki yazıyı çerçeveletecek."),
             selma("Gitmemiş. Bu bana yeter. Gerisini bilmek istemiyorum."),
             nar("Mektup çekmecende kalıyor. Bir akşam dükkânın zili çalıyor.", sfx="doorbell"),
             nar("Kapıda bastonlu, yaşlı bir adam. Elinde eski bir fötr şapka."),
             kemal("Selma'ya ne gösterdin?"),
             nar("Cevap vermiyorsun. Kemal tezgâha, sonra sana bakıyor."),
             kemal("Doğru olanı yaptığımı sandım. Bir öğretmen ona ne verebilirdi?"),
             kemal("Kırk yedi yıl her sabah o aynayı düşündüm. Ne yazdığını hiç bilmedim."),
             nar("Gidiyor. Çekmeceyi açıp mektuba bakıyorsun. İzmir'deki adres hâlâ orada."),
             photo_line("end_drawer", "Çekmecede bir mektup. Artık senin borcun."),
             nar("Nermin Hanım'ın neden sustuğunu ilk kez anlıyorsun."),
         ]},
    ],
    "epilogue": [
        nar("O gece dükkânda yalnızsın. Banyodaki musluk damlıyor.", sfx="drip"),
        nar("Torbanın boşalan yerine bir etiket yapıştırıyorsun: \"S. Kaya · teslim edildi.\""),
        nar("Rafın en alt katında, ıslanıp kurumuş bir torba gözüne takılıyor. Etiketi göl suyuyla solmuş: \"Göl Evi, Ağustos 1996.\"", sfx="bag"),
        photo_line("end_shelf", "Teslim edilmeyenler. Bir borç daha ödendi."),
    ],
}


# ---- Kapanış fotoğrafları
ENDING_PHOTOS = {}

# İzmir'de mezar: taş, papatyalar, yaşlı Selma'nın silueti
body = (sky() + rect(0, 260, 300, 140, '#7A7A5C') + '<path d="M110 300 V170 Q150 130 190 170 V300 Z" fill="#B8B0A6" stroke="#8C847A" stroke-width="3"/>'
        + '<text x="150" y="210" text-anchor="middle" font-family="Lora" font-size="15" fill="#3B3128">YUSUF KAYA</text>'
        + '<text x="150" y="232" text-anchor="middle" font-family="Lora" font-size="12" fill="#3B3128">1952 – 2019</text>'
        + bouquet(150, 290, 0.7) + figure(250, 360, 150, '#5E5A66'))
ENDING_PHOTOS['end_grave'] = photo(body, "'26 7 15", SKY_DEFS, 'Kapanış · mezar')

# Çekmecede mektup
body = rect(0, 0, 300, 400, '#3E3228') + rect(20, 120, 260, 200, '#5B4836', f'stroke="{INK}" stroke-width="4"') + rect(36, 136, 228, 168, '#2E2620') + envelope(70, 170, 160, 96, -6, 'Nermin Hanım\'a') + lamp(230, 30, 140, 0.4)
ENDING_PHOTOS['end_drawer'] = photo(body, "'26 7 20", GLOW_DEFS, 'Kapanış · çekmecede mektup')

# Teslim edilmeyenler rafı: "Göl Evi" torbası
bags = ''
for row, y in enumerate((70, 170, 270)):
    bags += rect(10, y + 80, 280, 10, '#4A3B2E')
    for i, x in enumerate(range(22, 280, 52)):
        h = 60 + (i * 7 + row * 11) % 18
        bags += f'<path d="M{x} {y+80} L{x+4} {y+80-h} Q{x+20} {y+70-h} {x+40} {y+80-h} L{x+44} {y+80} Z" fill="{"#8A7458" if (i+row)%2 else "#7A664E"}"/>'
body = rect(0, 0, 300, 400, '#3E3228') + bags + note(60, 300, 80, 30, ['Göl Evi'], rot=-3, size=14) + note(180, 100, 96, 30, ['S. Kaya ✓'], rot=3, size=13) + lamp(240, 30, 140, 0.4) + night(0.2)
ENDING_PHOTOS['end_shelf'] = photo(body, "'26 7 31", GLOW_DEFS, 'Kapanış · Göl Evi torbası')
