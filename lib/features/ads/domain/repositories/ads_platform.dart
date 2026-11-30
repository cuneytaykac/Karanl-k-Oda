/// Reklam ağının kendisi: başlatma ve oyuncu onayı (Avrupa'da GDPR).
/// Domain ve ekranlar hangi ağın kullanıldığını bilmez.
abstract interface class AdsPlatform {
  /// iPhone/iPad'de takip izni (ATT) penceresini gösterir; daha önce sorulduysa
  /// ya da başka platformdaysa hiçbir şey yapmaz. Reklam ağı başlamadan önce,
  /// ilk açılışta sorulur (Apple incelemesi bunu ister).
  Future<void> requestTrackingPermission();

  /// Gerekiyorsa onay formunu gösterir (yalnızca yasal zorunluluk olan bölgelerde),
  /// sonra reklam ağını başlatır. Reklam istenebilirse true döner.
  Future<bool> start();

  /// Oyuncunun onayını sonradan değiştirebileceği "Gizlilik seçenekleri" gerekli mi?
  Future<bool> privacyOptionsRequired();

  /// Gizlilik seçenekleri formunu gösterir.
  Future<void> showPrivacyOptions();
}
