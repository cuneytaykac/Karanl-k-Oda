import 'dart:async';

import 'package:app_tracking_transparency/app_tracking_transparency.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';

import '../../../../core/log.dart';
import '../../domain/repositories/ads_platform.dart';

/// Google AdMob + Google'ın onay aracı (UMP). Onay formunun içeriği (metinler,
/// diller, gizlilik politikası adresi) AdMob → Gizlilik ve mesajlaşma'da ayarlanır.
/// iPhone/iPad'deki takip izni (ATT) penceresi ise koddan, ilk açılışta sorulur
/// (bkz. [requestTrackingPermission]); UMP'ye bırakılmaz.
class AdmobPlatform implements AdsPlatform {
  AdmobPlatform({this.debugAsEurope = false});

  /// Geliştirirken Türkiye'den de Avrupa onay formunu görmek için.
  final bool debugAsEurope;

  @override
  Future<void> requestTrackingPermission() async {
    if (defaultTargetPlatform != TargetPlatform.iOS) return;
    final current = await AppTrackingTransparency.trackingAuthorizationStatus;
    if (current != TrackingStatus.notDetermined) return;
    // Uygulama tam açık değilken sorulursa iOS pencereyi göstermeden geri döner.
    await _untilActive();
    final status = await AppTrackingTransparency.requestTrackingAuthorization();
    devLog('[Reklam] Takip izni (ATT): $status');
  }

  Future<void> _untilActive() async {
    if (WidgetsBinding.instance.lifecycleState == AppLifecycleState.resumed) {
      return;
    }
    final resumed = Completer<void>();
    final listener = AppLifecycleListener(onResume: resumed.complete);
    await resumed.future;
    listener.dispose();
  }

  @override
  Future<bool> start() async {
    await _updateConsentInfo();
    await _showFormIfRequired();
    final allowed = await ConsentInformation.instance.canRequestAds();
    final status = await ConsentInformation.instance.getConsentStatus();
    devLog('[Reklam] Onay durumu: $status · reklam istenebilir: $allowed');
    if (allowed) {
      await MobileAds.instance.initialize();
      devLog('[Reklam] AdMob başlatıldı');
    }
    return allowed;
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
