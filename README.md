# Karanlık Oda

Nonogram tabanlı hikâye/gizem oyunu. Flutter · Android + iOS.

## Stack

| Alan | Kullanılan |
|---|---|
| Dil / SDK | Dart `^3.5`, Flutter |
| State + DI | `flutter_riverpod` 3 (`Notifier`, `Provider`, `ProviderScope.overrides`) |
| Navigasyon | `go_router` |
| Kalıcı veri | `hive_ce` (`settings`, `progress` box'ları) |
| Reklam / onay | `google_mobile_ads` (AdMob + UMP), `app_tracking_transparency` |
| Ses | `audioplayers` |
| Animasyon / vektör | `flutter_animate`, `flutter_svg` |
| L10n | `flutter_localizations` + `intl`, ARB → `gen-l10n` (`tr` şablon, `en`) |
| Test | `flutter_test`, `mocktail` |

Hedefler: Android `minSdk 23`, iOS `15.0`. CocoaPods kullanılır; `google_mobile_ads` SPM desteklemediği için
`flutter.config.enable-swift-package-manager: false`.

## Mimari

Feature-first, katmanlı yapı. Her feature `domain / data / presentation` olarak ayrılır; presentation katmanı
yalnızca domain arayüzlerini ve `core/di/providers.dart` sağlayıcılarını tanır.

```
lib/
  main.dart            bootstrap: Hive, içerik yükleme, ses, ProviderScope override'ları
  app.dart             MaterialApp.router + splash overlay + ads/ATT startup tetikleyicisi
  core/
    di/                domain arayüzü → implementasyon bağlantıları (test varsayılanları: NoAds*, InMemory*)
    storage/           Hive sarmalayıcısı; Hive yalnızca burada bilinir
    router/            route tanımları, resume location
    theme/             renk, tipografi, ölçü token'ları
    audio/ locale/ onboarding/ settings/ widgets/
  features/
    puzzle/domain/nonogram/   saf Dart motor: Board, Clues, Puzzle, Session, Solver
    content/                  case JSON → domain entity (CaseFile, PhotoSpec)
    progress/                 CaseProgress, ResumeTarget, ProgressRules; Hive / in-memory repo
    flow/                     oyun akışı state machine'i (NextStep use case)
    ads/                      AdsPlatform, RewardedAds, InterstitialAds, AdBreakPolicy, AdsCoordinator
    splash/ onboarding/ developing/ case_files/ develop/ inspect/
    story/ question/ finale/ notebook/ settings/
  l10n/                ARB + üretilen AppLocalizations
```

### State

- Ekran mantığı `Notifier` tabanlı view model'lerde (`PuzzleViewModel`, `StoryViewModel`, `TutorialViewModel`…);
  widget'lar yalnızca state çizer.
- Ekran bazlı state `NotifierProvider.autoDispose`, parametreli olanlar `.family`.
- Platform bağımlılıkları (`ContentRepository`, `ProgressRepository`, `AdsPlatform`, `RewardedAds`,
  `InterstitialAds`, `GameAudio`, `Storage`) `main()` içinde `overrides` ile verilir. Varsayılanlar
  side-effect'sizdir; testler ek kurulum olmadan çalışır.

### Oyun akışı

`flow/domain/usecases/next_step.dart`, ilerleme + içerikten sıradaki adımı hesaplar.
`FlowStep` sealed class'tır:

`NextPuzzle` · `ShowScene` · `AskQuestion` · `StartReel` · `ShowFinale` · `BackToDeveloping`

`FlowNavigator` (`BuildContext` extension) adımı route'a çevirir. Kare zinciri `pushReplacement` ile ilerler;
back stack Banyo sekmesinde kalır.

### Nonogram motoru

`features/puzzle/domain/nonogram/` Flutter import etmez.

- `Solver`: satır/sütun bazlı mantıksal çözücü. Her hat için ipucuyla uyumlu tüm yerleşimleri üretir,
  kesişimi sabitler, fixpoint'e kadar iterasyon yapar. `SolveResult.complete` hem tek çözüm hem de
  tahminsiz çözülebilirlik anlamına gelir.
- `Session`: oynanış state'i — tahta, araç, sürükleme (`startStroke`/`extendStroke`/`endStroke`), undo, ipucu.
- Testler: `test/engine/`.

### Reklam katmanı

- `AdsPlatform`: `requestTrackingPermission()` (ATT), `start()` (UMP consent → `MobileAds.initialize`),
  privacy options.
- Başlatma sırası: splash bitti → ATT (yalnızca iOS, `notDetermined` ise, app `resumed` olunca) →
  onboarding tamamlandıysa UMP + AdMob init → preload.
- `AdBreakPolicy`: ilk rulo reklamsız, interstitial'lar arası min. 10 dk, rewarded sonrası 3 dk cooldown.
- `AdsCoordinator`: init edilmeden hiçbir reklam isteği yapılmaz; rewarded `unavailable` döner.

### Kalıcı veri

| Box | İçerik |
|---|---|
| `settings` | oyuncu ayarları (`SettingsController`) |
| `progress` | Dosya başına `CaseProgress` (JSON map), mapper: `case_progress_mapper.dart` |

Hesap/sunucu yok; tüm veri cihazda.

## İçerik

```
assets/case_files/
  upcoming.json                 yayınlanmamış Dosyalar (tr/en başlık + özet)
  <case_id>/case.json           kaynak (tr)
  <case_id>/case.<lang>.json    çeviri; yapı birebir, yalnızca metin alanları farklı
  <case_id>/photos/
```

`case.json` şeması (özet):

```
{ id, number, title, summary, reelCount, tags, timeline, intro, people,
  reels: [ { number, title, intro, question,
             frames: [ { number, title, date, puzzle, photo, hotspots, reaction, search } ] } ],
  finale }
```

- İçerik dili cihaz dil tercihinden seçilir (`core/locale/content_language.dart`), desteklenmezse `en`.
- Yeni `photos/` klasörü `pubspec.yaml` `assets` listesine ayrıca eklenmeli (Flutter alt klasörleri taramaz).
- Bozuk içerikte uygulama `ContentRepositoryImpl.empty` ile açılır, hata `FlutterError.reportError`'a düşer.

Araçlar (`tools/story/`):

| Betik | Görev |
|---|---|
| `check.py` | tek çözüm / tahminsiz çözülebilirlik kontrolü, gerekirse onarım; hotspot kontrol sayfası |
| `translate_case.py <id> <lang>` | `case.json` + `translations/<id>.<lang>.json` → `case.<lang>.json`; eksik çeviride fail |
| `solvlib.py` | Python çözücü (içerik üretimi için) |

Ses efektleri `tools/*_sounds.py`, `tools/make_sounds.py` ile sentezlenir (numpy, scipy).

## Geliştirme

```sh
flutter pub get
flutter analyze
flutter test
```

`lib/core/dev_flags.dart` — yalnızca `kDebugMode`'da aktif:

| Flag | Etki |
|---|---|
| `kDevSkipButton` | bulmaca ekranında anında çözme |
| `kDevFrequentAdBreaks` | `AdBreakPolicy` süreleri sıfır |
| `kDevConsentAsEurope` | UMP `DebugGeography.debugGeographyEea` |

Konvansiyonlar:

- Renk/tipografi/ölçü yalnızca `core/theme/` token'larından.
- UI metni yalnızca ARB üzerinden (`context.l10n`); hardcoded string yok.
`docs/` — tanıtım ve gizlilik politikası sayfaları (statik HTML).
