# Göl Evi · çizim eklentileri. photolib'in üslubunu kullanır; önceki Dosyaların çıktısını değiştirmez
# (yalnızca yeni kişi adları ve yeni nesneler eklenir).
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import photolib
from photolib import *  # noqa: F401,F403
from photolib import INK, SKIN, rect, note, grad, wall_clock

ST1, ST2, ST2b, ST3, ST4 = "'96 8 12", "'96 8 13", "'96 8 14", "'96 8 15", "'96 8 16"
D1, D2, D2b, D3, D4 = '12 Ağustos 1996', '13 Ağustos 1996', '14 Ağustos 1996', '15 Ağustos 1996', '16 Ağustos 1996'
CASE_ID = 'lake_house'

# ------------------------------------------------------------------ kişiler
_orig_hair = photolib._hair


def _hair_lake(who, cx, cy, rx, ry):
    if who == 'deniz':  # uzun, düz, koyu; at kuyruğu omzunda
        return (f'<path d="M{cx-rx*1.05} {cy+ry*0.2} C{cx-rx*1.15} {cy-ry*1.2} {cx+rx*1.15} {cy-ry*1.2} {cx+rx*1.05} {cy+ry*0.2} '
                f'C{cx+rx*0.8} {cy-ry*0.62} {cx-rx*0.8} {cy-ry*0.62} {cx-rx*1.05} {cy+ry*0.2} Z" fill="#2A1E16"/>'
                f'<path d="M{cx+rx*0.9} {cy-ry*0.3} C{cx+rx*1.6} {cy+ry*0.2} {cx+rx*1.5} {cy+ry*1.3} {cx+rx*1.1} {cy+ry*1.7}" stroke="#2A1E16" stroke-width="{rx*0.42:.1f}" fill="none" stroke-linecap="round"/>')
    if who == 'deniz_short':  # kısa kesilmiş, kulak hizasında
        return (f'<path d="M{cx-rx*1.1} {cy+ry*0.45} C{cx-rx*1.25} {cy-ry*1.25} {cx+rx*1.25} {cy-ry*1.25} {cx+rx*1.1} {cy+ry*0.45} '
                f'L{cx+rx*0.9} {cy+ry*0.45} C{cx+rx*0.85} {cy-ry*0.5} {cx-rx*0.85} {cy-ry*0.5} {cx-rx*0.9} {cy+ry*0.45} Z" fill="#2A1E16"/>')
    if who == 'elif':  # kıvırcık, kahverengi
        return ''.join(f'<circle cx="{cx+dx*rx:.1f}" cy="{cy+dy*ry:.1f}" r="{rad*rx:.1f}" fill="#6A4A2E"/>'
                       for dx, dy, rad in ((-0.95, -0.2, 0.36), (-0.75, -0.75, 0.42), (-0.2, -1.0, 0.46), (0.35, -0.98, 0.44),
                                           (0.82, -0.68, 0.4), (1.0, -0.15, 0.34)))
    if who in ('turan', 'turan_old'):  # yana taranmış; gençken şakaklar kır, gözlüklü
        color = '#D2CCC2' if who == 'turan_old' else '#3A3028'
        out = (f'<path d="M{cx-rx} {cy-ry*0.2} C{cx-rx*0.98} {cy-ry*1.12} {cx+rx*0.98} {cy-ry*1.12} {cx+rx} {cy-ry*0.2} '
               f'C{cx+rx*0.5} {cy-ry*0.78} {cx-rx*0.3} {cy-ry*0.5} {cx-rx} {cy-ry*0.2} Z" fill="{color}"/>')
        if who == 'turan':
            out += (f'<path d="M{cx-rx*0.98} {cy-ry*0.25} v{ry*0.35} M{cx+rx*0.98} {cy-ry*0.25} v{ry*0.35}" stroke="#9A9288" stroke-width="{rx*0.18:.1f}"/>')
        out += (f'<g fill="none" stroke="{INK}" stroke-width="{rx*0.06:.1f}"><rect x="{cx-rx*0.72:.1f}" y="{cy-ry*0.18:.1f}" width="{rx*0.56:.1f}" height="{ry*0.34:.1f}" rx="{rx*0.08:.1f}"/>'
                f'<rect x="{cx+rx*0.16:.1f}" y="{cy-ry*0.18:.1f}" width="{rx*0.56:.1f}" height="{ry*0.34:.1f}" rx="{rx*0.08:.1f}"/>'
                f'<path d="M{cx-rx*0.16:.1f} {cy-ry*0.05:.1f} H{cx+rx*0.16:.1f}"/></g>')
        return out
    return _orig_hair(who, cx, cy, rx, ry)


photolib._hair = _hair_lake
photolib.BODY.update({'deniz': '#7A8A9A', 'deniz_short': '#5E6A74', 'elif': '#A86A3A', 'turan': '#4A4A50', 'turan_old': '#3E3A40'})
person = photolib.person

SKY_DEFS = grad('sky', '#D6C6A6', '#C8B897')
DUSK_DEFS = grad('sky', '#D89A6A', '#B8846A') + grad('water', '#9A7A66', '#5E4E4A')
NIGHT_DEFS = grad('sky', '#1E2030', '#2E2E3A') + grad('water', '#2A3036', '#161A1E')
DAWN_DEFS = grad('sky', '#B8B4BE', '#E2C6A0') + grad('water', '#8C9096', '#4E5660')


# ------------------------------------------------------------------ mekân
def lake_house(x=40, y=120, w=220, h=170, lit=False):
    """Ahşap göl evi: üçgen çatı, verandalı."""
    glass = '#F2D898' if lit else '#5E5446'
    return (f'<path d="M{x-14} {y} L{x+w/2} {y-80} L{x+w+14} {y} Z" fill="#5A3E2E"/>'
            + rect(x, y, w, h, '#9A7A58') + ''.join(f'<path d="M{x} {y+i} H{x+w}" stroke="#7A5E44" stroke-width="2"/>' for i in range(16, int(h), 16))
            + rect(x + 24, y + 30, 50, 50, glass, f'stroke="{INK}" stroke-width="4"') + rect(x + w - 74, y + 30, 50, 50, glass, f'stroke="{INK}" stroke-width="4"')
            + rect(x + w / 2 - 22, y + h - 80, 44, 80, '#4A3424', f'stroke="{INK}" stroke-width="3"')
            + rect(x - 20, y + h, w + 40, 12, '#6E5238') + ''.join(f'<path d="M{x-14+i*30} {y+h} v-50" stroke="#6E5238" stroke-width="5"/>' for i in range(0, int(w / 30) + 2)))


def dock(y=300, x0=0, x1=300):
    out = rect(x0, y, x1 - x0, 22, '#8A6E50') + ''.join(f'<path d="M{x} {y} V{y+22}" stroke="#6E5238" stroke-width="2"/>' for x in range(x0, x1, 18))
    out += ''.join(f'<rect x="{x}" y="{y+22}" width="10" height="70" fill="#5A4430"/>' for x in range(x0 + 20, x1, 90))
    return out


def rowboat(cx, cy, s=1.0, color='#7A4A32', oars=True):
    out = (f'<path d="M{cx-80*s} {cy} Q{cx} {cy+46*s} {cx+80*s} {cy} Z" fill="{color}"/>'
           f'<path d="M{cx-80*s} {cy} H{cx+80*s}" stroke="#4A2E1E" stroke-width="{5*s:.1f}"/>'
           f'<path d="M{cx-30*s} {cy} v{18*s} M{cx+30*s} {cy} v{18*s}" stroke="#4A2E1E" stroke-width="{4*s:.1f}"/>')
    if oars:
        out += (f'<path d="M{cx-40*s} {cy-6*s} L{cx-110*s} {cy+30*s}" stroke="#B8977A" stroke-width="{5*s:.1f}"/>'
                f'<path d="M{cx+40*s} {cy-6*s} L{cx+110*s} {cy+30*s}" stroke="#B8977A" stroke-width="{5*s:.1f}"/>')
    return out


def violin(cx, cy, s=1.0, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})">'
            f'<path d="M{cx} {cy-70*s} C{cx+34*s} {cy-70*s} {cx+38*s} {cy-30*s} {cx+22*s} {cy-12*s} C{cx+40*s} {cy+6*s} {cx+44*s} {cy+60*s} {cx} {cy+64*s} '
            f'C{cx-44*s} {cy+60*s} {cx-40*s} {cy+6*s} {cx-22*s} {cy-12*s} C{cx-38*s} {cy-30*s} {cx-34*s} {cy-70*s} {cx} {cy-70*s} Z" fill="#8A4A22"/>'
            f'<rect x="{cx-5*s}" y="{cy-140*s}" width="{10*s}" height="{120*s}" fill="#2A1E16"/>'
            f'<circle cx="{cx}" cy="{cy-146*s}" r="{9*s}" fill="#5A3418"/>'
            f'<path d="M{cx-12*s} {cy-6*s} q-6 12 0 22 M{cx+12*s} {cy-6*s} q6 12 0 22" stroke="#2A1E16" stroke-width="{3*s:.1f}" fill="none"/>'
            f'<rect x="{cx-14*s}" y="{cy+30*s}" width="{28*s}" height="{6*s}" fill="#2A1E16"/></g>')


def violin_case(x, y, w=200, h=80, open_=False, lock=True, empty=False):
    out = (f'<path d="M{x} {y+h/2} C{x} {y} {x+w*0.3} {y} {x+w*0.45} {y+h*0.18} C{x+w*0.6} {y} {x+w} {y+h*0.15} {x+w} {y+h/2} '
           f'C{x+w} {y+h*0.85} {x+w*0.6} {y+h} {x+w*0.45} {y+h*0.82} C{x+w*0.3} {y+h} {x} {y+h} {x} {y+h/2} Z" fill="#2E2A26"/>')
    if open_:
        out += (f'<path d="M{x+10} {y+h/2} C{x+10} {y+12} {x+w*0.3} {y+12} {x+w*0.45} {y+h*0.26} C{x+w*0.6} {y+12} {x+w-10} {y+h*0.2} {x+w-10} {y+h/2} '
                f'C{x+w-10} {y+h*0.8} {x+w*0.6} {y+h-12} {x+w*0.45} {y+h*0.74} C{x+w*0.3} {y+h-12} {x+10} {y+h-12} {x+10} {y+h/2} Z" fill="#6A2E3A"/>')
        if not empty:
            out += violin(x + w * 0.62, y + h / 2, 0.32, 90)
    if lock:
        lx, ly = x + w * 0.45, y + h * 0.5
        out += (f'<path d="M{lx-9} {ly-6} v-10 a9 9 0 0 1 18 0 v10" stroke="#B9A27A" stroke-width="4" fill="none"/>'
                f'<rect x="{lx-13}" y="{ly-6}" width="26" height="22" rx="3" fill="#C9A34E"/><circle cx="{lx}" cy="{ly+4}" r="3" fill="#3B2E1E"/>')
    return out


def music_stand(x, y, lines=()):
    out = f'<path d="M{x} {y+40} V{y+200} M{x-30} {y+200} L{x} {y+170} L{x+30} {y+200}" stroke="#2A221B" stroke-width="4" fill="none"/>'
    out += rect(x - 50, y - 30, 100, 70, '#2A221B')
    out += note(x - 44, y - 26, 88, 60, lines, rot=0, size=12)
    return out


def calendar(x, y, w=110, h=120, month='AĞUSTOS', circle=16):
    out = rect(x, y, w, h, '#E9DFC9', f'stroke="{INK}" stroke-width="2"') + rect(x, y, w, 22, '#A8392E')
    out += f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-family="Lora" font-size="12" font-weight="600" fill="#F1E8D6">{month}</text>'
    cw, chh = w / 7, (h - 28) / 5
    for d in range(1, 32):
        i = d + 2  # 1 Ağustos 1996 Perşembe (hafta pazartesi başlar)
        cx, cy = x + (i % 7) * cw + cw / 2, y + 28 + (i // 7) * chh + chh * 0.7
        if cy > y + h:
            continue
        out += f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" font-family="JetBrainsMono" font-size="8" fill="{INK}">{d}</text>'
        if d == circle:
            out += f'<circle cx="{cx:.1f}" cy="{cy-3:.1f}" r="7" fill="none" stroke="#A8392E" stroke-width="2"/>'
    return out


def torn_letter(x, y, lines, rot=-8):
    t = ''.join(f'<text x="{x+12}" y="{y+26+i*16}" font-family="Lora" font-size="12" fill="{INK}">{l}</text>' for i, l in enumerate(lines))
    return (f'<g transform="rotate({rot} {x+70} {y+50})"><path d="M{x} {y} H{x+140} L{x+132} {y+30} L{x+142} {y+60} L{x+128} {y+100} H{x} Z" fill="#E9DFC9" stroke="#B8A88A"/>{t}</g>'
            f'<g transform="rotate({rot+20} {x+200} {y+80})"><path d="M{x+160} {y+30} L{x+240} {y+34} V{y+130} H{x+164} L{x+172} {y+90} Z" fill="#E2D6BC" stroke="#B8A88A"/></g>')


def bin_(x, y, w=110, h=130):
    return f'<path d="M{x} {y} H{x+w} L{x+w-12} {y+h} H{x+12} Z" fill="#5E5A52"/>' + ''.join(f'<path d="M{x+18+i*18} {y+10} V{y+h-8}" stroke="#4A463E" stroke-width="3"/>' for i in range(5))


def bus(x, y, s=1.0, color='#C8A24A', sign='İZMİR'):
    out = (rect(x, y, 260 * s, 110 * s, color, f'rx="{10*s:.1f}"') + rect(x, y + 74 * s, 260 * s, 8 * s, '#8A3A2E')
           + ''.join(rect(x + 14 * s + i * 50 * s, y + 14 * s, 38 * s, 34 * s, '#4E5456') for i in range(5))
           + f'<circle cx="{x+50*s:.1f}" cy="{y+110*s:.1f}" r="{18*s:.1f}" fill="#141210"/><circle cx="{x+210*s:.1f}" cy="{y+110*s:.1f}" r="{18*s:.1f}" fill="#141210"/>'
           + rect(x + 10 * s, y - 18 * s, 90 * s, 18 * s, '#2A221B'))
    out += f'<text x="{x+55*s:.1f}" y="{y-4*s:.1f}" text-anchor="middle" font-family="JetBrainsMono" font-size="{12*s:.0f}" font-weight="700" fill="#F2D898">{sign}</text>'
    return out


def bus_stop(x, base, h=150, label='OTOBÜS'):
    return (f'<path d="M{x} {base} V{base-h}" stroke="#3B3128" stroke-width="5"/>'
            + f'<circle cx="{x}" cy="{base-h-6}" r="22" fill="#E9DFC9" stroke="#3B3128" stroke-width="4"/>'
            + f'<text x="{x}" y="{base-h-2}" text-anchor="middle" font-family="JetBrainsMono" font-size="8" font-weight="700" fill="{INK}">{label}</text>')


def ticket(x, y, lines, rot=-6):
    t = ''.join(f'<text x="{x+14}" y="{y+30+i*20}" font-family="JetBrainsMono" font-size="{14 if i==0 else 12}" font-weight="700" fill="{INK}">{l}</text>' for i, l in enumerate(lines))
    return (f'<g transform="rotate({rot} {x+110} {y+60})"><rect x="{x}" y="{y}" width="220" height="{30+20*len(lines)}" fill="#E8D6A0" stroke="#8C7A5E" stroke-width="2"/>'
            f'<path d="M{x+170} {y} V{y+30+20*len(lines)}" stroke="#8C7A5E" stroke-width="2" stroke-dasharray="4 4"/>{t}</g>')


def tin_box(x, y, w=150, h=90, coins=True):
    out = rect(x, y, w, h, '#7A2E2A', f'rx="8" stroke="#4A1E1A" stroke-width="3"')
    out += rect(x + 8, y + 8, w - 16, h - 16, '#3B2E24', 'rx="4"')
    if coins:
        out += ''.join(f'<circle cx="{x+24+(i*29)%(w-40)}" cy="{y+26+(i*17)%(h-46)}" r="10" fill="#C9A34E" stroke="#8C7030" stroke-width="2"/>' for i in range(9))
        out += ''.join(rect(x + 14 + i * 8, y + h - 34 - i * 4, 60, 22, '#8EA07A', 'stroke="#5E6E4E" stroke-width="2" rx="2"') for i in range(3))
    return out


def stopwatch(cx, cy, r, m, s):
    """Kronometre: (dakika, saniye) yazısı."""
    return (f'<rect x="{cx-8}" y="{cy-r-18}" width="16" height="14" fill="#8C847A"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#B8B0A6" stroke="#5E5A52" stroke-width="5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-10}" fill="#E9DFC9"/>'
            f'<text x="{cx}" y="{cy+r*0.16:.1f}" text-anchor="middle" font-family="JetBrainsMono" font-size="{r*0.42:.0f}" font-weight="700" fill="{INK}">{m:02d}:{s:02d}</text>')


def towel(x, y, w=110, h=40, color='#A8392E'):
    return (rect(x, y, w, h, color, 'rx="4"') + rect(x, y + 6, w, 4, '#E9DFC9') + rect(x, y + h - 10, w, 4, '#E9DFC9')
            + f'<path d="M{x+w+10} {y+h} q10 -14 26 -4 l-2 8 Z" fill="#5A4430"/><path d="M{x+w+42} {y+h} q10 -14 26 -4 l-2 8 Z" fill="#5A4430"/>')


def armchair(x, y, s=1.0):
    return (f'<path d="M{x} {y+150*s} V{y+20*s} Q{x} {y} {x+20*s} {y} H{x+160*s} Q{x+180*s} {y} {x+180*s} {y+20*s} V{y+150*s} Z" fill="#6A3E2E"/>'
            + rect(x - 16 * s, y + 70 * s, 40 * s, 90 * s, '#5A3426', f'rx="{10*s:.1f}"') + rect(x + 156 * s, y + 70 * s, 40 * s, 90 * s, '#5A3426', f'rx="{10*s:.1f}"'))


def blanket(x, y, w, h, color='#7A8A5E'):
    return (f'<path d="M{x} {y} C{x+w*0.3} {y-14} {x+w*0.7} {y+14} {x+w} {y} V{y+h} H{x} Z" fill="{color}"/>'
            + ''.join(f'<path d="M{x+i} {y+4} V{y+h}" stroke="#5E6E4A" stroke-width="3"/>' for i in range(14, int(w), 28)))


def moon(cx, cy, r=18):
    return f'<circle cx="{cx}" cy="{cy}" r="{r*2.4}" fill="url(#glow)" opacity="0.35"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#E9E2CE"/>'


def key_small(x, y, s=1.0, rot=-20):
    return (f'<g transform="rotate({rot} {x} {y})"><circle cx="{x}" cy="{y}" r="{10*s}" fill="none" stroke="#C9A34E" stroke-width="{4*s:.1f}"/>'
            f'<path d="M{x+10*s} {y} H{x+50*s} M{x+40*s} {y} v{8*s} M{x+48*s} {y} v{6*s}" stroke="#C9A34E" stroke-width="{4*s:.1f}" fill="none"/></g>')


def envelope(x, y, w, h, rot=0, label=None):
    out = (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E6DCC4" stroke="#B8A88A"/>'
           f'<path d="M{x} {y} L{x+w/2} {y+h*0.55} L{x+w} {y}" fill="none" stroke="#B8A88A" stroke-width="1.5"/>')
    if label:
        out += f'<text x="{x+w/2}" y="{y+h*0.8}" text-anchor="middle" font-family="Caveat" font-size="{h*0.22:.0f}" fill="{INK}">{label}</text>'
    return out + '</g>'


def hs(id, x, y, r, kind, title, body, tag=None, person=None):
    d = {"id": id, "x": x, "y": y, "r": r, "kind": kind, "title": title, "body": body}
    if tag:
        d["tag"] = tag
    if person:
        d["person"] = person
    return d


def turan(t, **k): return {"speaker": "turan", "text": t, **k}
def nar(t, **k): return {"speaker": None, "text": t, **k}
def photo_line(name, caption): return {"speaker": None, "style": "photo", "image": f"assets/case_files/{CASE_ID}/photos/{name}.svg", "text": caption}
