import 'dart:math' as math;

import 'dart:ui' show PointMode;
import 'package:flutter/material.dart';

import 'splash_scene.dart';
import 'splash_title.dart';

/// Banyo tepsisi sahnesi: tepedeki kırmızı güvenlik lambası titreyerek yanar →
/// yukarıdan bir damla düşer, sıvıda halkalar yayılır → sıvının altında boş bir
/// fotoğraf kâğıdı belirir → karanlık odada olduğu gibi önce gölgeler, sonra ara
/// tonlar çıkar: lamba, aydınlık kapı ve şapkalı bir siluet → "KARANLIK ODA".
/// Üstünde film greni ve vinyet vardır. Zamanı dışarıdan alır ([t], 0–1);
/// kendisi durumsuzdur.
class TraySplash extends StatelessWidget {
  const TraySplash({super.key, required this.t});
  final double t;

  // ---- Zaman çizelgesi (0–1)
  static const _lightEnd = 0.2;
  static const _dropStart = 0.12;
  static const _impact = 0.26;
  static const _paperStart = 0.28;
  static const _paperEnd = 0.42;
  static const _devStart = 0.36;
  static const _devEnd = 0.74;
  static const _titleStart = 0.66;
  static const _titleEnd = 0.84;
  static const _outStart = 0.9;

  double _phase(double a, double b) => ((t - a) / (b - a)).clamp(0.0, 1.0);

  /// Güvenlik lambası: iki kez titreyip yavaşça tam parlaklığa çıkar.
  double _light() {
    final p = _phase(0, _lightEnd);
    if (p <= 0) return 0;
    if (p < 0.12) return 0.5;
    if (p < 0.2) return 0.06;
    if (p < 0.3) return 0.7;
    if (p < 0.36) return 0.15;
    return 0.15 + 0.85 * Curves.easeOut.transform((p - 0.36) / 0.64);
  }

  @override
  Widget build(BuildContext context) {
    final out = Curves.easeIn.transform(_phase(_outStart, 1));
    return Opacity(
      opacity: 1 - out,
      child: ColoredBox(
        color: const Color(0xFF0A0807),
        child: LayoutBuilder(builder: (context, box) {
          final geo = _TrayGeometry(box.biggest);
          final title = Curves.easeOutCubic
              .transform(_phase(_titleStart, _titleEnd));
          return CustomPaint(
            painter: _TrayPainter(
              geo: geo,
              light: _light(),
              drop: _phase(_dropStart, _impact),
              ripple: _phase(_impact, _impact + 0.5),
              paper: Curves.easeOut.transform(_phase(_paperStart, _paperEnd)),
              develop: _phase(_devStart, _devEnd),
              t: t,
            ),
            foregroundPainter: _GrainPainter(t: t, strength: _light()),
            child: SizedBox.expand(
              child: Stack(
                children: [
                  Positioned(
                    left: 0,
                    right: 0,
                    top: geo.titleTop,
                    child: SplashTitle(
                      title: title,
                      tagline: Curves.easeOut.transform(
                          _phase(_titleEnd - 0.06, _titleEnd + 0.08)),
                      glow: title,
                    ),
                  ),
                ],
              ),
            ),
          );
        }),
      ),
    );
  }
}

/// Sahnedeki yerleşim: hem ressam hem başlık aynı ölçüleri kullanır.
class _TrayGeometry {
  _TrayGeometry(this.size)
      : trayW = math.min(size.width * 0.84, 380.0),
        center = Offset(size.width / 2, size.height * 0.42);

  final Size size;
  final double trayW;
  final Offset center;

  double get trayH => trayW * 0.8;
  double get titleTop => center.dy + trayH / 2 + 40;
}

class _TrayPainter extends CustomPainter {
  _TrayPainter({
    required this.geo,
    required this.light,
    required this.drop,
    required this.ripple,
    required this.paper,
    required this.develop,
    required this.t,
  });

  final _TrayGeometry geo;
  final double light; // 0–1 kırmızı ışık
  final double drop; // 0–1 damlanın düşüşü
  final double ripple; // 0–1 halkaların yayılması
  final double paper; // 0–1 kâğıdın sıvının altında belirmesi
  final double develop; // 0–1 görüntünün çıkması
  final double t;

  static const _safelight = Color(0xFFE0503F);
  static const _paperColor = Color(0xFFEFE5D2);
  static const _ink = Color(0xFF1C1714);
  static const _tones = [0.0, 0.26, 0.5, 0.74, 0.92];

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final center = geo.center;
    final trayW = geo.trayW, trayH = geo.trayH;

    // Kırmızı güvenlik ışığı: tepedeki lambadan aşağı yayılır.
    final lampPos = Offset(w / 2, 0);
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = RadialGradient(
          colors: [
            _safelight.withValues(alpha: 0.34 * light),
            const Color(0xFF4A140E).withValues(alpha: 0.24 * light),
            const Color(0x00000000),
          ],
          stops: const [0, 0.45, 1],
        ).createShader(
            Rect.fromCircle(center: lampPos, radius: size.height * 0.85)),
    );
    _paintLamp(canvas, lampPos);

    // Tepsinin masaya düşen gölgesi.
    final tray = RRect.fromRectAndRadius(
        Rect.fromCenter(center: center, width: trayW, height: trayH),
        const Radius.circular(18));
    canvas.drawRRect(
      tray.shift(const Offset(0, 14)),
      Paint()
        ..color = Colors.black.withValues(alpha: 0.6)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 18),
    );

    // Kenar: ışığın vurduğu üst kenar daha parlak, alt kenar gölgede.
    canvas.drawRRect(
      tray,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            Color.lerp(const Color(0xFF1A1210), const Color(0xFF8A3A2C), light)!,
            Color.lerp(const Color(0xFF120C0A), const Color(0xFF3C1712), light)!,
          ],
        ).createShader(tray.outerRect),
    );
    final liquid = tray.deflate(9);
    canvas.drawRRect(
      liquid,
      Paint()
        ..shader = RadialGradient(
          center: const Alignment(0, -0.6),
          radius: 1.1,
          colors: [
            Color.lerp(const Color(0xFF0E0A09), const Color(0xFF2A1511), light)!,
            Color.lerp(const Color(0xFF0A0807), const Color(0xFF120A08), light)!,
          ],
        ).createShader(liquid.outerRect),
    );
    // Kenarın iç çizgisinde ince bir ışık.
    canvas.drawRRect(
      tray.deflate(1),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1
        ..color = const Color(0xFFF1A08F).withValues(alpha: 0.22 * light),
    );

    canvas.save();
    canvas.clipRRect(liquid);

    // Tepsinin tabanındaki oluklar.
    final rib = Paint()
      ..strokeWidth = 2
      ..color = Colors.black.withValues(alpha: 0.35);
    final ribHi = Paint()
      ..strokeWidth = 1
      ..color = _safelight.withValues(alpha: 0.07 * light);
    for (var i = 1; i < 6; i++) {
      final y = liquid.top + liquid.height * i / 6;
      canvas.drawLine(Offset(liquid.left, y), Offset(liquid.right, y), rib);
      canvas.drawLine(
          Offset(liquid.left, y + 2), Offset(liquid.right, y + 2), ribHi);
    }

    if (paper > 0) _paintPrint(canvas, center, trayW);

    // Sıvının kendisi: kâğıdın üstünde hafif koyu bir katman.
    canvas.drawRRect(
        liquid, Paint()..color = const Color(0xFF1A0E0B).withValues(alpha: 0.22));

    // Halkalar: damlanın değdiği yerden yayılır, söner.
    if (ripple > 0 && ripple < 1) {
      for (var k = 0; k < 3; k++) {
        final p = (ripple * 1.3 - k * 0.15).clamp(0.0, 1.0);
        if (p <= 0) continue;
        final radius = trayW * 0.75 * Curves.easeOut.transform(p);
        canvas.drawCircle(
          center,
          radius,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = 2.2 * (1 - p) + 0.5
            ..color = const Color(0xFFF1E8D6).withValues(alpha: 0.45 * (1 - p)),
        );
      }
    }

    // Sıvı yüzeyinde lambanın yansıması: yavaşça kayan bulanık bir parıltı.
    final sheen = Rect.fromCenter(
        center: center +
            Offset(-trayW * 0.18 + t * trayW * 0.3, -trayH * 0.28),
        width: trayW * 0.55,
        height: trayH * 0.14);
    canvas.drawOval(
      sheen,
      Paint()
        ..color = const Color(0xFFF3B3A4).withValues(alpha: 0.08 * light)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 14),
    );
    canvas.restore();

    // Damla: yukarıdan hızlanarak düşer, uzar.
    if (drop > 0 && drop < 1) {
      final y = -20 + (center.dy + 20) * Curves.easeIn.transform(drop);
      final stretch = 1 + 1.6 * drop;
      canvas.drawOval(
        Rect.fromCenter(
            center: Offset(center.dx, y), width: 7, height: 7 * stretch),
        Paint()..color = const Color(0xFFF1E8D6).withValues(alpha: 0.85),
      );
      canvas.drawOval(
        Rect.fromCenter(
            center: Offset(center.dx, y), width: 16, height: 16 * stretch),
        Paint()
          ..color = _safelight.withValues(alpha: 0.25)
          ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 6),
      );
    }
  }

  /// Tavandan sarkan güvenlik lambası.
  void _paintLamp(Canvas canvas, Offset top) {
    final housing = RRect.fromRectAndCorners(
      Rect.fromCenter(center: top + const Offset(0, 6), width: 64, height: 28),
      bottomLeft: const Radius.circular(10),
      bottomRight: const Radius.circular(10),
    );
    canvas.drawRRect(housing, Paint()..color = const Color(0xFF17110F));
    final lens = Rect.fromCenter(
        center: top + const Offset(0, 17), width: 44, height: 7);
    canvas.drawOval(
      lens.inflate(10),
      Paint()
        ..color = _safelight.withValues(alpha: 0.55 * light)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 12),
    );
    canvas.drawOval(
      lens,
      Paint()
        ..color = Color.lerp(
            const Color(0xFF2A1210), const Color(0xFFFF8A72), light)!,
    );
  }

  /// Sıvının altındaki fotoğraf kâğıdı: önce boş, sonra görüntü çıkar.
  void _paintPrint(Canvas canvas, Offset center, double trayW) {
    const rows = kSplashScene;
    final cols = rows.first.length, n = rows.length;
    final printW = trayW * 0.7;
    final border = printW * 0.05;
    final cell = (printW - border * 2) / cols;
    final printH = cell * n + border * 2;

    // Su altında hafif dalgalanma: banyo ilerledikçe durulur.
    final wobble = (1 - develop) * 2.5;
    canvas.save();
    canvas.translate(center.dx + math.sin(t * 18) * wobble,
        center.dy + math.cos(t * 15) * wobble * 0.6);
    canvas.rotate(-0.035);

    final a = paper;
    final rect =
        Rect.fromCenter(center: Offset.zero, width: printW, height: printH);
    canvas.drawRect(
      rect.shift(const Offset(2, 4)),
      Paint()
        ..color = Colors.black.withValues(alpha: 0.5 * a)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 6),
    );
    canvas.drawRect(rect, Paint()..color = _paperColor.withValues(alpha: a));

    if (develop > 0) {
      final origin = rect.topLeft + Offset(border, border);
      final px = Paint();
      for (var r = 0; r < n; r++) {
        final row = rows[r];
        for (var c = 0; c < cols; c++) {
          final v = row.codeUnitAt(c) - 48;
          if (v <= 0) continue;
          final dark = _tones[v];
          // Karanlık odadaki gibi: koyu tonlar önce, açık tonlar sonra çıkar.
          final start = (1 - dark) * 0.42 + _hash(r, c) * 0.2;
          final p = ((develop - start) / 0.38).clamp(0.0, 1.0);
          if (p <= 0) continue;
          px.color = Color.lerp(_paperColor, _ink, dark * p)!;
          canvas.drawRect(
              Rect.fromLTWH(origin.dx + c * cell, origin.dy + r * cell,
                  cell + 0.6, cell + 0.6),
              px);
        }
      }
    }

    // Güvenlik ışığı kâğıdı kırmızıya boyar.
    canvas.drawRect(
      rect,
      Paint()
        ..color = const Color(0xFFFFC4B4).withValues(alpha: 0.8 * light * a)
        ..blendMode = BlendMode.multiply,
    );
    canvas.restore();
  }

  static double _hash(int r, int c) {
    final x = math.sin(r * 127.1 + c * 311.7) * 43758.5453;
    return x - x.floorToDouble();
  }

  @override
  bool shouldRepaint(_TrayPainter old) => true;
}

/// Film greni ve vinyet: sahnenin tamamının üstünde, saniyede 24 kez değişir.
class _GrainPainter extends CustomPainter {
  _GrainPainter({required this.t, required this.strength});
  final double t;
  final double strength;

  @override
  void paint(Canvas canvas, Size size) {
    final rect = Offset.zero & size;
    canvas.drawRect(
      rect,
      Paint()
        ..shader = RadialGradient(
          center: const Alignment(0, -0.15),
          radius: 0.95,
          colors: [
            const Color(0x00000000),
            Colors.black.withValues(alpha: 0.7),
          ],
          stops: const [0.55, 1],
        ).createShader(rect),
    );

    final rnd = math.Random((t * 3.4 * 24).floor());
    final count = (size.width * size.height / 140).round();
    final light = <Offset>[], dark = <Offset>[];
    for (var i = 0; i < count; i++) {
      final o =
          Offset(rnd.nextDouble() * size.width, rnd.nextDouble() * size.height);
      (i.isEven ? light : dark).add(o);
    }
    final pt = Paint()
      ..strokeWidth = 1.2
      ..strokeCap = StrokeCap.round;
    canvas.drawPoints(
        PointMode.points,
        light,
        pt
          ..color =
              const Color(0xFFFFE6D8).withValues(alpha: 0.035 + 0.04 * strength));
    canvas.drawPoints(
        PointMode.points, dark, pt..color = Colors.black.withValues(alpha: 0.25));
  }

  @override
  bool shouldRepaint(_GrainPainter old) => true;
}
