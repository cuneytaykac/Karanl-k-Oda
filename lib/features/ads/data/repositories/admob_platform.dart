import 'dart:async';
import 'dart:io' show Platform;

import 'package:app_tracking_transparency/app_tracking_transparency.dart';
import 'package:flutter/widgets.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';

import '../../../../core/log.dart';
import '../../domain/repositories/ads_platform.dart';

/// Google AdMob + Google'ın onay aracı (UMP). Onay formunun içeriği (metinler,
/// diller, gizlilik politikası adresi) AdMob → Gizlilik ve mesajlaşma'da ayarlanır.
/// iPhone'daki takip izni (ATT) penceresi de aynı akışta gösterilir.
class AdmobPlatform implements AdsPlatform {
  AdmobPlatform({this.debugAsEurope = false});

  /// Geliştirirken Türkiye'den de Avrupa onay formunu görmek için.
  final bool debugAsEurope;

  @override
  Future<bool> start() async {
    await _updateConsentInfo();
    await _showFormIfRequired();
    await _requestTrackingIfStillUndetermined();
    final allowed = await ConsentInformation.instance.canRequestAds();
    final status = await ConsentInformation.instance.getConsentStatus();
    devLog('[Reklam] Onay durumu: $status · reklam istenebilir: $allowed');
    if (allowed) {
      await MobileAds.instance.initialize();
      devLog('[Reklam] AdMob başlatıldı');
    }
    return allowed;
  }

  /// Güvence: UMP takip izni (ATT) penceresini normalde kendisi gösterir; ama
  /// AdMob'daki "IDFA açıklama" mesajı yayında değilse ya da onay bilgisi
  /// alınamadıysa (internet yok) pencere hiç çıkmaz ve Apple incelemesi
  /// reddeder. İzin hâlâ sorulmamışsa burada doğrudan sorulur. Reklam ağı
  /// bundan sonra başlar.
  Future<void> _requestTrackingIfStillUndetermined() async {
    if (!Platform.isIOS) return;
    try {
      var status = await AppTrackingTransparency.trackingAuthorizationStatus;
      // iOS, uygulama tam etkin (active) değilken gelen isteği pencere
      // göstermeden düşürür ve "notDetermined" döner. Bu yüzden önce uygulamanın
      // ön planda olmasını bekle, düşerse birkaç kez yeniden dene.
      for (var attempt = 0;
          attempt < 3 && status == TrackingStatus.notDetermined;
          attempt++) {
        await _waitUntilResumed();
        await Future<void>.delayed(const Duration(milliseconds: 600));
        status = await AppTrackingTransparency.requestTrackingAuthorization();
        devLog('[Reklam] Takip izni (ATT) denemesi ${attempt + 1}: $status');
      }
    } catch (e) {
      devLog('[Reklam] Takip izni sorulamadı: $e');
    }
  }

  /// Uygulama ön planda ve etkin olana kadar bekler.
  Future<void> _waitUntilResumed() async {
    final binding = WidgetsBinding.instance;
    if (binding.lifecycleState == AppLifecycleState.resumed) return;
    final resumed = Completer<void>();
    final listener = AppLifecycleListener(onResume: () {
      if (!resumed.isCompleted) resumed.complete();
    });
    try {
      await resumed.future;
    } finally {
      listener.dispose();
    }
  }

  Future<void> _updateConsentInfo() {
    final done = Completer<void>();
    final params = ConsentRequestParameters(
      consentDebugSettings: debugAsEurope
          ? ConsentDebugSettings(debugGeography: DebugGeography.debugGeographyEea)
          : null,
    );
    ConsentInformation.instance.requestConsentInfoUpdate(
      params,
      done.complete,
      (error) {
        // Bilgi alınamazsa (örn. internet yok) eski onay durumuyla devam edilir.
        devLog('Onay bilgisi alınamadı: ${error.message}');
        done.complete();
      },
    );
    return done.future;
  }

  Future<void> _showFormIfRequired() {
    final done = Completer<void>();
    ConsentForm.loadAndShowConsentFormIfRequired((error) {
      if (error != null) devLog('Onay formu: ${error.message}');
      done.complete();
    });
    return done.future;
  }

  @override
  Future<bool> privacyOptionsRequired() async =>
      await ConsentInformation.instance.getPrivacyOptionsRequirementStatus() ==
      PrivacyOptionsRequirementStatus.required;

  @override
  Future<void> showPrivacyOptions() {
    final done = Completer<void>();
    ConsentForm.showPrivacyOptionsForm((error) {
      if (error != null) devLog('Gizlilik seçenekleri: ${error.message}');
      done.complete();
    });
    return done.future;
  }
}
