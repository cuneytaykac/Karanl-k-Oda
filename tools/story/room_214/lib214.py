# Oda 214 · çizim eklentileri. photolib'in üslubunu kullanır; wrong_man çıktısını değiştirmez
# (yalnızca yeni kişi adları ve yeni nesneler eklenir).
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import photolib
from photolib import *  # noqa: F401,F403
from photolib import INK, SKIN, rect, note, grad, wall_clock

ST1, ST2, ST3, ST4 = "'79 7 12", "'79 7 13", "'79 7 14", "'79 7 15"
D1, D2, D3, D4 = '12 Temmuz 1979', '13 Temmuz 1979', '14 Temmuz 1979', '15 Temmuz 1979'

# ------------------------------------------------------------------ kişiler
_orig_hair = photolib._hair


def _hair214(who, cx, cy, rx, ry):
    if who == 'selma':  # uzun, düz, koyu; omuzlara iniyor
        return (f'<path d="M{cx-rx*1.1} {cy+ry*1.35} C{cx-rx*1.35} {cy-ry*0.4} {cx-rx*0.9} {cy-ry*1.22} {cx} {cy-ry*1.16} '
                f'C{cx+rx*0.9} {cy-ry*1.22} {cx+rx*1.35} {cy-ry*0.4} {cx+rx*1.1} {cy+ry*1.35} L{cx+rx*0.86} {cy+ry*1.35} '
                f'C{cx+rx*0.96} {cy} {cx+rx*0.8} {cy-ry*0.62} {cx} {cy-ry*0.64} C{cx-rx*0.8} {cy-ry*0.62} {cx-rx*0.96} {cy} {cx-rx*0.86} {cy+ry*1.35} Z" fill="#3A2A1E"/>')
    if who == 'selma_old':  # kır saç, topuz
        return (f'<circle cx="{cx-rx*0.1}" cy="{cy-ry*1.05}" r="{rx*0.4:.1f}" fill="#B8B0A6"/>'
                f'<path d="M{cx-rx*1.05} {cy+ry*0.1} C{cx-rx*1.1} {cy-ry*1.1} {cx+rx*1.1} {cy-ry*1.1} {cx+rx*1.05} {cy+ry*0.1} C{cx+rx*0.7} {cy-ry*0.7} {cx-rx*0.7} {cy-ry*0.7} {cx-rx*1.05} {cy+ry*0.1} Z" fill="#B8B0A6"/>')
    if who == 'yusuf':  # gür saç, favoriler, bıyık
        return (f'<path d="M{cx-rx*1.08} {cy+ry*0.35} C{cx-rx*1.2} {cy-ry*1.25} {cx+rx*1.2} {cy-ry*1.25} {cx+rx*1.08} {cy+ry*0.35} '
                f'L{cx+rx*0.92} {cy+ry*0.2} C{cx+rx*0.8} {cy-ry*0.55} {cx-rx*0.8} {cy-ry*0.55} {cx-rx*0.92} {cy+ry*0.2} Z" fill="#2A1F18"/>'
                f'<path d="M{cx-rx*0.45} {cy+ry*0.52} Q{cx} {cy+ry*0.3} {cx+rx*0.45} {cy+ry*0.52} Q{cx} {cy+ry*0.44} {cx-rx*0.45} {cy+ry*0.52} Z" fill="#2A1F18"/>')
    if who in ('kemal', 'kemal_old', 'kemal_bare'):  # kalın bıyık; gençken fötr şapka
        old = who == 'kemal_old'
        stache = '#A8A096' if old else '#1E1814'
        out = f'<path d="M{cx-rx*0.55} {cy+ry*0.55} Q{cx} {cy+ry*0.22} {cx+rx*0.55} {cy+ry*0.55} Q{cx} {cy+ry*0.48} {cx-rx*0.55} {cy+ry*0.55} Z" fill="{stache}"/>'
        if who != 'kemal':  # şapkasız: geriye taranmış saç
            color = '#C8C0B4' if old else '#1E1814'
            return out + f'<path d="M{cx-rx} {cy-ry*0.3} C{cx-rx} {cy-ry*1.0} {cx+rx} {cy-ry*1.0} {cx+rx} {cy-ry*0.3} C{cx+rx*0.6} {cy-ry*0.7} {cx-rx*0.6} {cy-ry*0.7} {cx-rx} {cy-ry*0.3} Z" fill="{color}"/>'
        return out + hat(cx, cy - ry * 0.62, rx)
    return _orig_hair(who, cx, cy, rx, ry)


photolib._hair = _hair214
photolib.BODY.update({'selma': '#9A6A3A', 'selma_old': '#5E5A66', 'yusuf': '#6E5A3E', 'kemal': '#2E2A26', 'kemal_old': '#3E3A36', 'kemal_bare': '#2E2A26'})
person = photolib.person


def hat(cx, brim_y, rx, color='#2E2822'):
    """Fötr şapka: (cx, brim_y) siperin ortası."""
    return (f'<path d="M{cx-rx*0.85} {brim_y} L{cx-rx*0.72} {brim_y-rx*0.95} Q{cx} {brim_y-rx*1.15} {cx+rx*0.72} {brim_y-rx*0.95} L{cx+rx*0.85} {brim_y} Z" fill="{color}"/>'
            f'<rect x="{cx-rx*0.84:.1f}" y="{brim_y-rx*0.3:.1f}" width="{rx*1.68:.1f}" height="{rx*0.22:.1f}" fill="#141210"/>'
            f'<ellipse cx="{cx}" cy="{brim_y}" rx="{rx*1.55:.1f}" ry="{rx*0.16:.1f}" fill="{color}"/>')


def hat_figure(x, feet, h, color='#2E2A26'):
    """Uzakta şapkalı adam."""
    return figure(x, feet, h, color) + hat(x, feet - h * 0.97, h * 0.11)


# ------------------------------------------------------------------ mekân
def sky(top='#D6C6A6', bottom='#C8B897'):
    return rect(0, 0, 300, 400, 'url(#sky)')


SKY_DEFS = grad('sky', '#D6C6A6', '#C8B897')
NIGHT_DEFS = grad('sky', '#2A2A34', '#3E3A3A')


def hotel_front(x=30, y=40, w=240, h=300, sign='PALAS OTEL', mark_214=False, lit=None):
    """Otelin cephesi: üç kat pencere, ikinci katta köşe balkon (214)."""
    out = [rect(x, y, w, h, '#B8A486'), rect(x, y, w, 14, '#8C7A5E')]
    out.append(rect(x + 40, y + 22, w - 80, 30, '#3B3128'))
    out.append(f'<text x="{x+w/2}" y="{y+43}" text-anchor="middle" font-family="Lora" font-size="18" font-weight="600" fill="#E9DFC9">{sign}</text>')
    for row in range(3):
        for col in range(4):
            wx, wy = x + 18 + col * 56, y + 70 + row * 70
            glass = '#F2D898' if lit and (row, col) in lit else '#5E5446'
            out.append(rect(wx, wy, 36, 46, glass, f'stroke="{INK}" stroke-width="3"'))
    bx, by = x + 18 + 3 * 56 - 6, y + 70 + 70 + 46
    out.append(rect(bx, by, 48, 6, '#3B3128') + ''.join(f'<path d="M{bx+4+i*8} {by} v-16" stroke="#3B3128" stroke-width="2"/>' for i in range(6)))
    out.append(rect(bx, by - 18, 48, 3, '#3B3128'))
    if mark_214:
        out.append(f'<circle cx="{bx+24}" cy="{by-22}" r="34" fill="none" stroke="#F1E8D6" stroke-width="1.5" stroke-dasharray="4 4" opacity="0.6"/>')
    out.append(rect(x + w / 2 - 22, y + h - 60, 44, 60, '#4A3B2E', f'stroke="{INK}" stroke-width="3"'))
    return ''.join(out)


def station(clock=(14, 20)):
    out = [rect(0, 0, 300, 400, 'url(#sky)'), rect(0, 60, 300, 170, '#A8966E'), rect(0, 60, 300, 16, '#7A6A52')]
    out.append(rect(70, 90, 160, 30, '#3B3128'))
    out.append('<text x="150" y="112" text-anchor="middle" font-family="Lora" font-size="18" font-weight="600" fill="#E9DFC9">İSTASYON</text>')
    out.append(wall_clock(150, 165, 26, *clock))
    out.append(rect(0, 230, 300, 50, '#6E5E47') + rect(0, 280, 300, 120, '#8A7A5C'))
    out.append('<path d="M0 292 H300 M0 330 H300" stroke="#4E453A" stroke-width="4"/>')
    return ''.join(out)


def train(x, y, s=1.0):
    return (f'<rect x="{x}" y="{y}" width="{180*s}" height="{90*s}" rx="{8*s}" fill="#4A4E48"/>'
            + ''.join(f'<rect x="{x+12*s+i*42*s:.1f}" y="{y+14*s:.1f}" width="{30*s:.1f}" height="{26*s:.1f}" fill="#C8BC9E"/>' for i in range(4))
            + f'<rect x="{x}" y="{y+56*s:.1f}" width="{180*s:.1f}" height="{6*s:.1f}" fill="#A8392E"/>')


def streetlamp(x, base, h=200, glow=True):
    out = ''
    if glow:
        out += f'<circle cx="{x+22}" cy="{base-h+14}" r="80" fill="url(#glow)" opacity="0.7"/>'
    return out + (f'<path d="M{x} {base} V{base-h} q0 -10 14 -10 h8" stroke="#1C1714" stroke-width="5" fill="none"/>'
                  f'<path d="M{x+12} {base-h-2} L{x+32} {base-h-2} L{x+28} {base-h+12} L{x+16} {base-h+12} Z" fill="#2A221B"/>'
                  f'<circle cx="{x+22}" cy="{base-h+10}" r="4" fill="#F6E8C2"/>')


def square_night(water=False):
    """Gece, balkondan meydan: parke taşı, çeşme."""
    out = [rect(0, 0, 300, 400, 'url(#sky)'), rect(0, 150, 300, 250, '#3A342E')]
    out += [f'<path d="M0 {y} H300" stroke="#2A2622" stroke-width="2" opacity="0.6"/>' for y in range(170, 400, 24)]
    return ''.join(out)


def balcony_rail(y=330):
    return rect(0, y, 300, 8, '#1C1714') + rect(0, y + 60, 300, 10, '#1C1714') + ''.join(
        f'<path d="M{x} {y} V{y+60}" stroke="#1C1714" stroke-width="5"/>' for x in range(10, 300, 26))


def sedan(x, y, s=1.0, color='#2E2A26'):
    """Koyu renk araba, yandan. (x, y) sol alt."""
    def p(px, py): return f'{x+px*s:.1f} {y+py*s:.1f}'
    return (f'<path d="M{p(0,-28)} C{p(4,-52)} {p(26,-58)} {p(58,-60)} L{p(86,-92)} C{p(98,-102)} {p(176,-102)} {p(190,-92)} L{p(222,-60)} C{p(248,-56)} {p(262,-48)} {p(264,-28)} V{y-10*s:.1f} H{x:.1f} Z" fill="{color}"/>'
            f'<path d="M{p(92,-88)} L{p(72,-62)} H{p(134,-62)} V{p(134,-90)} Z" fill="#4E5456"/>'
            f'<path d="M{p(142,-90)} V{p(142,-62)} H{p(212,-62)} L{p(186,-88)} Z" fill="#4E5456"/>'
            f'<circle cx="{x+54*s:.1f}" cy="{y-8*s:.1f}" r="{20*s:.1f}" fill="#141210"/><circle cx="{x+210*s:.1f}" cy="{y-8*s:.1f}" r="{20*s:.1f}" fill="#141210"/>'
            f'<circle cx="{x+54*s:.1f}" cy="{y-8*s:.1f}" r="{7*s:.1f}" fill="#7A7268"/><circle cx="{x+210*s:.1f}" cy="{y-8*s:.1f}" r="{7*s:.1f}" fill="#7A7268"/>')


def plate(x, y, text, w=150, h=40):
    return (rect(x, y, w, h, '#E9DFC9', f'stroke="{INK}" stroke-width="4" rx="4"')
            + f'<text x="{x+w/2}" y="{y+h*0.72}" text-anchor="middle" font-family="JetBrainsMono" font-size="{h*0.6:.0f}" font-weight="700" fill="{INK}">{text}</text>')


def key(x, y, s=1.0, num='214'):
    return (f'<circle cx="{x}" cy="{y}" r="{16*s}" fill="none" stroke="#B9A27A" stroke-width="{5*s:.1f}"/>'
            f'<path d="M{x+16*s} {y} H{x+90*s} M{x+70*s} {y} v{14*s} M{x+82*s} {y} v{10*s}" stroke="#B9A27A" stroke-width="{6*s:.1f}" fill="none"/>'
            f'<path d="M{x-14*s} {y+8*s} L{x-30*s} {y+40*s}" stroke="#8C7A5E" stroke-width="{2*s:.1f}"/>'
            f'<g transform="rotate(-12 {x-40*s} {y+70*s})"><rect x="{x-66*s}" y="{y+40*s}" width="{52*s}" height="{64*s}" rx="{8*s}" fill="#8A5A2B"/>'
            f'<text x="{x-40*s}" y="{y+82*s}" text-anchor="middle" font-family="Lora" font-size="{20*s:.0f}" font-weight="600" fill="#F1E8D6">{num}</text></g>')


def ring(cx, cy, r, letter=None, gold='#C9A34E'):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{gold}" stroke-width="{r*0.28:.1f}"/>'
    if letter:
        out += (f'<rect x="{cx-r*0.7:.1f}" y="{cy-r*1.75:.1f}" width="{r*1.4:.1f}" height="{r*1.1:.1f}" rx="{r*0.15:.1f}" fill="{gold}"/>'
                f'<rect x="{cx-r*0.52:.1f}" y="{cy-r*1.6:.1f}" width="{r*1.04:.1f}" height="{r*0.8:.1f}" fill="#3B2E1E"/>'
                f'<text x="{cx}" y="{cy-r*0.95:.1f}" text-anchor="middle" font-family="Lora" font-size="{r*0.7:.1f}" font-weight="700" fill="{gold}">{letter}</text>')
    return out


def envelope(x, y, w, h, rot=0, label=None):
    out = (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E6DCC4" stroke="#B8A88A"/>'
           f'<path d="M{x} {y} L{x+w/2} {y+h*0.55} L{x+w} {y}" fill="none" stroke="#B8A88A" stroke-width="1.5"/>')
    if label:
        out += f'<text x="{x+w/2}" y="{y+h*0.8}" text-anchor="middle" font-family="Caveat" font-size="{h*0.22:.0f}" fill="{INK}">{label}</text>'
    return out + '</g>'


def door(x, y, w, h, num=None, light=False):
    out = rect(x, y, w, h, '#5A4636', f'stroke="{INK}" stroke-width="4"') + rect(x + 12, y + 16, w - 24, h * 0.36, '#4E3C2E') + rect(x + 12, y + h * 0.5, w - 24, h * 0.42, '#4E3C2E')
    out += f'<circle cx="{x+w-16}" cy="{y+h*0.52}" r="5" fill="#C9A34E"/>'
    if num:
        out += f'<text x="{x+w/2}" y="{y+h*0.3}" text-anchor="middle" font-family="Lora" font-size="20" font-weight="600" fill="#C9A34E">{num}</text>'
    if light:
        out += rect(x, y + h, w, 5, '#F2D898')
    return out


def mirror(x, y, w, h, fog=0.0, lines=(), size=24):
    out = (rect(x - 8, y - 8, w + 16, h + 16, '#8C7A5E') + rect(x, y, w, h, '#9AA4A2')
           + f'<path d="M{x+20} {y+h} L{x+w*0.6} {y}" stroke="#E2E6E2" stroke-width="16" opacity="0.18"/>')
    if fog:
        out += rect(x, y, w, h, '#E2E2DC', f'opacity="{fog}"')
    for i, l in enumerate(lines):
        out += (f'<text x="{x+w/2}" y="{y+h*0.32+i*size*1.3:.1f}" text-anchor="middle" font-family="Caveat" font-size="{size}" '
                f'fill="#6E7A7C" opacity="0.95">{l}</text>')
    return out


def suitcase(x, y, w=150, h=100, color='#6E4A32'):
    return (rect(x + w * 0.36, y - 18, w * 0.28, 22, 'none', f'stroke="#3B2E24" stroke-width="6" rx="6"')
            + rect(x, y, w, h, color, f'stroke="#3B2E24" stroke-width="3" rx="8"')
            + f'<path d="M{x+w*0.25} {y} V{y+h} M{x+w*0.75} {y} V{y+h}" stroke="#4A3424" stroke-width="5"/>'
            + f'<circle cx="{x+w*0.2}" cy="{y+12}" r="4" fill="#C9A34E"/><circle cx="{x+w*0.8}" cy="{y+12}" r="4" fill="#C9A34E"/>')


def bed(y=230, sleeper=False, ring_on_pillow=False, empty=False):
    out = rect(0, y, 300, 400 - y, '#6A5440') + rect(0, y + 10, 300, 120, '#E2D6BC')
    out += f'<ellipse cx="80" cy="{y+20}" rx="62" ry="22" fill="#F1E8D6"/><ellipse cx="220" cy="{y+20}" rx="62" ry="22" fill="#F1E8D6"/>'
    if sleeper:
        out += (f'<path d="M30 {y+18} C40 {y-14} 120 {y-14} 130 {y+18} Z" fill="#3A2A1E"/>'
                f'<ellipse cx="84" cy="{y+16}" rx="26" ry="18" fill="{SKIN}"/>'
                f'<path d="M70 {y+16} q6 4 12 0 M88 {y+16} q6 4 12 0" stroke="#3B2E24" stroke-width="2" fill="none"/>'
                f'<path d="M0 {y+40} C80 {y+30} 160 {y+60} 300 {y+44} V400 H0 Z" fill="#C8BC9E"/>')
    elif empty:
        out += f'<path d="M0 {y+48} C90 {y+70} 170 {y+40} 300 {y+56} V400 H0 Z" fill="#C8BC9E"/><path d="M150 {y+50} q30 20 80 4" stroke="#B0A486" stroke-width="3" fill="none"/>'
    if ring_on_pillow:
        out += ring(220, y + 16, 9)
    return out


def phone(x, y, s=1.0):
    return (f'<path d="M{x} {y+60*s} L{x+16*s} {y+12*s} H{x+104*s} L{x+120*s} {y+60*s} Z" fill="#2E2A26"/>'
            f'<circle cx="{x+60*s}" cy="{y+40*s}" r="{18*s}" fill="#C8BC9E"/><circle cx="{x+60*s}" cy="{y+40*s}" r="{6*s}" fill="#2E2A26"/>'
            f'<path d="M{x+4*s} {y+8*s} C{x+20*s} {y-14*s} {x+100*s} {y-14*s} {x+116*s} {y+8*s}" stroke="#2E2A26" stroke-width="{14*s:.1f}" fill="none" stroke-linecap="round"/>')


def tea_glass(x, y, s=1.0):
    return (f'<path d="M{x} {y} L{x+30*s} {y} L{x+24*s} {y+44*s} L{x+6*s} {y+44*s} Z" fill="#A8392E" opacity="0.75"/>'
            f'<ellipse cx="{x+15*s}" cy="{y+48*s}" rx="{24*s}" ry="{6*s}" fill="#E2D6BC"/>')


def register_book(x, y, w, h, rows):
    out = rect(x, y, w, h, '#E6DCC4', f'stroke="{INK}" stroke-width="3"') + f'<path d="M{x+w/2} {y} V{y+h}" stroke="#8C7A5E" stroke-width="3"/>'
    for i, (a, b) in enumerate(rows):
        yy = y + 30 + i * 26
        out += (f'<text x="{x+10}" y="{yy}" font-family="Caveat" font-size="17" fill="{INK}">{a}</text>'
                f'<text x="{x+w/2+10}" y="{yy}" font-family="Caveat" font-size="17" fill="{INK}">{b}</text>'
                f'<path d="M{x+6} {yy+6} H{x+w-6}" stroke="#C8BC9E" stroke-width="1"/>')
    return out


def money(x, y, w=120, h=56):
    return ''.join(rect(x + i * 6, y - i * 6, w, h, '#8EA07A', f'stroke="#5E6E4E" stroke-width="2" rx="3"') for i in range(3))


def bouquet(cx, cy, s=1.0):
    out = f'<path d="M{cx} {cy+80*s} L{cx-10*s} {cy} M{cx} {cy+80*s} L{cx+10*s} {cy} M{cx} {cy+80*s} L{cx} {cy-6*s}" stroke="#4E5A3A" stroke-width="{3*s:.1f}"/>'
    for dx, dy in ((-22, -8), (0, -20), (22, -8), (-12, 10), (12, 10)):
        out += f'<circle cx="{cx+dx*s}" cy="{cy+dy*s}" r="{12*s}" fill="#F1E8D6"/><circle cx="{cx+dx*s}" cy="{cy+dy*s}" r="{4*s}" fill="#D8B04A"/>'
    return out


def hs(id, x, y, r, kind, title, body, tag=None, person=None):
    d = {"id": id, "x": x, "y": y, "r": r, "kind": kind, "title": title, "body": body}
    if tag:
        d["tag"] = tag
    if person:
        d["person"] = person
    return d


def selma(t, **k): return {"speaker": "selma", "text": t, **k}
def kemal(t, **k): return {"speaker": "kemal", "text": t, **k}
def nar(t, **k): return {"speaker": None, "text": t, **k}
def photo_line(name, caption): return {"speaker": None, "style": "photo", "image": f"assets/case_files/room_214/photos/{name}.svg", "text": caption}
