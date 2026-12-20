#!/usr/bin/env python3
"""Draws the Nexonix icon theme into Nexonix/ and writes preview.html. `--check` compares instead of writing."""
import filecmp, math, os, shutil, sys, tempfile

T = math.tan(math.radians(14))
MINT = ("#B4F5D2", "#5ED99E")
DEEP = ("#2FA474", "#0E5742")
DEEP_TILE = ("#2FA474", "#15704F")
LIGHT = ("#F6F8F8", "#C4CACD")
INK = "#17785A"
PALE = "#B4F5D2"


def rp(pts, r):
    d = ""
    for i, p in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % len(pts)]

        def toward(q):
            dx, dy = q[0] - p[0], q[1] - p[1]
            n = math.hypot(dx, dy)
            k = min(r, n / 2) / n
            return p[0] + dx * k, p[1] + dy * k

        t1, t2 = toward(a), toward(b)
        d += ("M" if i == 0 else "L") + f"{t1[0]:.1f} {t1[1]:.1f}Q{p[0]} {p[1]} {t2[0]:.1f} {t2[1]:.1f}"
    return d + "Z"


def rect(x, y, w, h, r, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def line(pts, w, color, extra=""):
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def flap_pts(x0, x1, yl, yb):
    return [(x0, yl), (x1, yl - (x1 - x0) * T), (x1, yb), (x0, yb)]


def grad(i, c, y0, y1):
    return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}"><stop offset="0" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient>'


def lift(i="s", dy=-6, sd=22, o=".45"):
    return f'<filter id="{i}" x="-25%" y="-35%" width="150%" height="180%"><feDropShadow dx="0" dy="{dy}" stdDeviation="{sd}" flood-color="#000" flood-opacity="{o}"/></filter>'


def doc(defs, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">\n<defs>\n{defs}\n</defs>\n{body}\n</svg>\n'


# ---------- folder family ----------

BACK = ("M208 196H400C430 196 452 208 468 232L484 256C496 274 512 284 540 284H816A80 80 0 0 1 896 364V730A80 80 0 0 1 816 810H208"
        "A80 80 0 0 1 128 730V276A80 80 0 0 1 208 196Z")
FLAP_Y = 560
FLAP = rp(flap_pts(128, 896, FLAP_Y, 810), 64)
FLAP_TOP = FLAP_Y - 768 * T


def folder_defs():
    return "\n".join([grad("b", DEEP, 196, 810), grad("f", MINT, FLAP_TOP, 810), lift(), f'<clipPath id="c"><path d="{FLAP}"/></clipPath>'])


def folder_body(emblem=""):
    x1, x2 = 176, 850
    hy = lambda x: FLAP_Y - (x - 128) * T + 11
    return (f'<path d="{BACK}" fill="url(#b)"/>\n<path d="{FLAP}" fill="url(#f)" filter="url(#s)"/>\n'
            f'<path d="M{x1} {hy(x1):.0f}L{x2} {hy(x2):.0f}" stroke="#fff" stroke-opacity=".6" stroke-width="8" stroke-linecap="round" clip-path="url(#c)"/>' + emblem)


def emblem(inner, extra_defs=""):
    return f'<g transform="translate(392 520) scale(1)" fill="{INK}" opacity=".95">{inner}</g>'


def e_local(inner):
    return f'<g transform="translate(380 526) scale(1.1)" fill="{INK}" stroke="none">{inner}</g>'


S = 28  # emblem stroke


def em_docs():
    return (f'<path d="{rp([(50,20),(150,20),(190,60),(190,220),(50,220)],16)}"/>' + line([(85, 120), (155, 120)], 18, PALE) + line([(85, 165), (155, 165)], 18, PALE))


def em_download():
    return line([(120, 30), (120, 150)], 30, INK) + line([(62, 100), (120, 158), (178, 100)], 30, INK) + line([(52, 208), (188, 208)], 30, INK)


def em_note():
    return f'<circle cx="82" cy="182" r="38"/>' + line([(118, 176), (118, 40)], 26, INK) + f'<path d="M118 36L192 62V112L118 90Z"/>'


def em_pictures():
    return '<circle cx="176" cy="66" r="32"/>' + f'<path d="{rp([(16,208),(90,92),(136,160),(170,118),(226,208)],14)}"/>'


def em_video():
    return f'<path d="{rp([(66,30),(66,210),(210,120)],22)}"/>'


def em_templates():
    return (rect(34, 34, 80, 80, 18, INK) + rect(126, 34, 80, 80, 18, INK) + rect(34, 126, 80, 80, 18, INK)
            + f'<rect x="135" y="135" width="62" height="62" rx="14" fill="none" stroke="{INK}" stroke-width="18"/>')


def em_share():
    return (line([(62, 120), (180, 52)], 18, INK) + line([(62, 120), (180, 188)], 18, INK)
            + '<circle cx="62" cy="120" r="36"/><circle cx="180" cy="52" r="36"/><circle cx="180" cy="188" r="36"/>')


def em_remote():
    return line([(58, 182), (178, 62)], 30, INK) + line([(86, 56), (184, 56), (184, 154)], 30, INK)


def em_home():
    return f'<path d="{rp([(120,28),(222,118),(194,118),(194,208),(46,208),(46,118),(18,118)],14)}"/>' + rect(98, 140, 44, 68, 10, PALE)


def em_desktop():
    return rect(24, 36, 192, 132, 24, INK) + line([(120, 172), (120, 204)], 30, INK) + line([(72, 208), (168, 208)], 28, INK)


PLACES = {
    "folder": "", "user-home": em_home, "user-desktop": em_desktop, "folder-documents": em_docs,
    "folder-download": em_download, "folder-music": em_note, "folder-pictures": em_pictures,
    "folder-videos": em_video, "folder-templates": em_templates, "folder-publicshare": em_share,
    "folder-remote": em_remote,
}


def place(fn):
    return doc(folder_defs(), folder_body(e_local(fn()) if fn else ""))


def bin_icon(full):
    body_pts = [(290, 380), (734, 380), (698, 840), (326, 840)]
    flap = rp([(290, 640), (734, 640 - 444 * T), (698, 840), (326, 840)], 56)
    back = rp(body_pts, 56)
    paper = ""
    if full:
        paper = ('<g filter="url(#p)"><path d="' + rp([(330, 360), (610, 300), (640, 400), (360, 440)], 18) + '" fill="url(#l)"/></g>'
                 '<path d="' + rp([(420, 330), (700, 240), (740, 350), (460, 420)], 18) + '" fill="url(#l)"/>')
    defs = "\n".join([grad("b", DEEP, 380, 840), grad("f", MINT, 480, 840), grad("l", LIGHT, 240, 440), lift(), lift("p", 8, 14, ".35"),
                      f'<clipPath id="c"><path d="{back}"/></clipPath>'])
    lid = ('<g transform="rotate(-14 512 320)" filter="url(#s)"><rect x="236" y="270" width="552" height="92" rx="46" fill="url(#f)"/>'
           '<rect x="420" y="214" width="184" height="64" rx="32" fill="url(#f)"/></g>')
    body = (f'<path d="{back}" fill="url(#b)"/><g clip-path="url(#c)"><path d="{rp([(240,560),(800,560-560*T),(800,900),(240,900)],1)}" fill="url(#f)" filter="url(#s)"/></g>'
            + line([(440, 560), (456, 780)], 30, "#0E5742", 'opacity=".5"') + line([(584, 560), (568, 780)], 30, "#0E5742", 'opacity=".5"')
            + paper + lid)
    return doc(defs, body)


# ---------- drives ----------

def drive_parts(prefix=""):
    d = rp(flap_pts(130, 894, 640, 760), 56)
    return (f'<rect x="130" y="320" width="764" height="440" rx="90" fill="url(#b)"/>'
            f'<path d="{d}" fill="url(#f)" filter="url(#s)"/>'
            + f'<circle cx="236" cy="702" r="22" fill="#0E5742"/>' + line([(310, 702), (420, 702)], 26, "#0E5742", 'opacity=".55"'))


def drive_defs():
    return "\n".join([grad("b", DEEP, 320, 760), grad("f", MINT, 450, 760), lift()])


def usb():
    d = rp(flap_pts(250, 820, 590, 700), 56)
    defs = "\n".join([grad("b", DEEP, 380, 700), grad("f", MINT, 450, 700), grad("l", LIGHT, 440, 600), lift()])
    return doc(defs, rect(110, 440, 180, 160, 26, "url(#l)") + rect(160, 480, 40, 36, 8, "#7C868C") + rect(220, 480, 40, 36, 8, "#7C868C")
               + rect(250, 380, 570, 320, 90, "url(#b)") + f'<path d="{d}" fill="url(#f)" filter="url(#s)"/>' + '<circle cx="728" cy="440" r="26" fill="#0E0F10" opacity=".55"/>')


def optical():
    defs = "\n".join([grad("f", MINT, 180, 844), '<mask id="m"><rect width="1024" height="1024" fill="#fff"/><circle cx="512" cy="512" r="46" fill="#000"/></mask>',
                      grad("b", DEEP, 380, 640), lift("s", 16, 20, ".4")])
    return doc(defs, '<g filter="url(#s)"><circle cx="512" cy="512" r="340" fill="url(#f)" mask="url(#m)"/></g>'
               '<circle cx="512" cy="512" r="150" fill="url(#b)" mask="url(#m)"/>'
               '<path d="M270 400A260 260 0 0 1 400 272" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="22" stroke-linecap="round"/>')


# ---------- sheets (file types) ----------

SX0, SX1, SY0, SY1, FOLD = 212, 812, 112, 912, 170
SHEET = rp([(SX0, SY0), (SX1 - FOLD, SY0), (SX1, SY0 + FOLD), (SX1, SY1), (SX0, SY1)], 56)
BAND = rp(flap_pts(SX0, SX1, 760, SY1), 56)
BAND_TOP = 760 - 600 * T


def sheet_icon(glyph):
    defs = "\n".join([grad("l", LIGHT, SY0, SY1), grad("f", MINT, BAND_TOP, SY1), grad("k", ("#B9C2C7", "#8A949A"), SY0, SY0 + FOLD),
                      lift("s", -6, 18, ".4"), lift("h", 14, 18, ".4"), f'<clipPath id="c"><path d="{SHEET}"/></clipPath>'])
    fold = rp([(SX1 - FOLD, SY0), (SX1 - FOLD, SY0 + FOLD), (SX1, SY0 + FOLD)], 24)
    body = (f'<g filter="url(#h)"><path d="{SHEET}" fill="url(#l)"/></g><path d="{fold}" fill="url(#k)"/>'
            f'<g clip-path="url(#c)"><path d="{BAND}" fill="url(#f)" filter="url(#s)"/></g>'
            f'<g transform="translate(356 296) scale(1.3)" fill="{INK}" stroke="none">{glyph}</g>')
    return doc(defs, body)


def g_text():
    return "".join(line([(20, y), (20 + w, y)], 26, INK) for y, w in [(40, 200), (95, 170), (150, 200), (205, 110)])


def g_script():
    return line([(40, 50), (110, 120), (40, 190)], 28, INK) + line([(130, 192), (204, 192)], 28, INK)


def g_source():
    return line([(70, 60), (20, 120), (70, 180)], 26, INK) + line([(170, 60), (220, 120), (170, 180)], 26, INK) + line([(138, 40), (102, 200)], 24, INK)


def g_html():
    return line([(70, 60), (20, 120), (70, 180)], 26, INK) + line([(170, 60), (220, 120), (170, 180)], 26, INK) + '<circle cx="120" cy="120" r="20"/>'


def g_doc():
    return rect(20, 30, 150, 40, 20, INK) + line([(20, 118), (220, 118)], 26, INK) + line([(20, 172), (180, 172)], 26, INK)


def g_sheet():
    return (f'<rect x="22" y="32" width="196" height="176" rx="26" fill="none" stroke="{INK}" stroke-width="20"/>'
            + line([(22, 92), (218, 92)], 16, INK) + line([(22, 150), (218, 150)], 16, INK) + line([(104, 32), (104, 208)], 16, INK))


def g_slides():
    bars = rect(52, 98, 30, 44, 8, INK) + rect(100, 74, 30, 68, 8, INK) + rect(148, 52, 30, 90, 8, INK)
    return (f'<rect x="14" y="26" width="212" height="136" rx="24" fill="none" stroke="{INK}" stroke-width="20"/>' + bars
            + line([(120, 164), (120, 212)], 24, INK) + line([(76, 214), (164, 214)], 24, INK))


def g_pdf():
    return f'<path d="{rp([(56,16),(184,16),(184,226),(120,170),(56,226)],14)}"/>'


def g_image():
    return '<circle cx="172" cy="68" r="34"/>' + f'<path d="{rp([(14,208),(86,96),(132,162),(166,120),(228,208)],14)}"/>'


def g_audio():
    return em_note()


def g_video():
    return em_video()


def g_package():
    return (rect(26, 64, 188, 146, 22, INK) + rect(14, 24, 212, 56, 18, INK)
            + f'<path d="M120 24V196" stroke="{PALE}" stroke-width="18" stroke-dasharray="24 20" fill="none"/>')


def g_exec():
    pins = "".join(line(p, 20, INK) for p in [[(90, 20), (90, 52)], [(150, 20), (150, 52)], [(90, 188), (90, 220)], [(150, 188), (150, 220)],
                                              [(20, 90), (52, 90)], [(20, 150), (52, 150)], [(188, 90), (220, 90)], [(188, 150), (220, 150)]])
    return pins + rect(48, 48, 144, 144, 28, INK) + rect(94, 94, 52, 52, 12, PALE)


def g_cd():
    return '<circle cx="120" cy="120" r="102"/><circle cx="120" cy="120" r="30" fill="#F6F8F8"/>'


def g_font():
    return line([(30, 212), (120, 30), (210, 212)], 34, INK) + line([(66, 152), (174, 152)], 26, INK)


def g_unknown():
    return (f'<ellipse cx="76" cy="120" rx="42" ry="72" fill="none" stroke="{INK}" stroke-width="28"/>'
            + line([(176, 48), (176, 192)], 28, INK) + line([(142, 80), (176, 48)], 28, INK))


MIMES = {
    "text-x-generic": g_text, "text-x-script": g_script, "text-x-source": g_source, "text-html": g_html,
    "x-office-document": g_doc, "x-office-spreadsheet": g_sheet, "x-office-presentation": g_slides,
    "application-pdf": g_pdf, "image-x-generic": g_image, "audio-x-generic": g_audio, "video-x-generic": g_video,
    "package-x-generic": g_package, "application-x-executable": g_exec, "application-x-cd-image": g_cd,
    "font-x-generic": g_font, "application-x-generic": g_unknown,
}
COPIES = {"application-octet-stream": "application-x-generic"}

# ---------- app tiles ----------

TY0, TY1 = 220, 804


def tile(glyph, extra_defs=""):
    defs = "\n".join([grad("m", MINT, TY0, TY1), grad("d", DEEP_TILE, TY0, TY1), grad("l", LIGHT, TY0, TY1), lift("s", 16, 16, ".55"), extra_defs])
    return doc(defs, rect(0, 0, 1024, 1024, 228, "#0E0F10") + glyph)


def a_files():
    return (f'<g transform="translate(512 512) scale(.66) translate(-512 -503)"><defs>{folder_defs()}</defs>{folder_body()}</g>')


def a_terminal():
    return (rect(222, 270, 580, 484, 80, "url(#d)") + line([(350, 430), (456, 512), (350, 594)], 66, "url(#m)", 'filter="url(#s)"')
            + rect(510, 580, 190, 58, 29, "url(#l)"))


def a_settings():
    out = ""
    for y, kx in [(350, 420), (512, 620), (674, 380)]:
        out += rect(240, y - 24, 544, 48, 24, "url(#d)") + f'<circle cx="{kx}" cy="{y}" r="66" fill="url(#m)" filter="url(#s)"/>'
    return out


def a_software():
    back = f'<path d="{rp([(300, 400), (724, 400), (790, 800), (234, 800)], 64)}" fill="url(#d)"/>'
    fl = rp(flap_pts(262, 762, 650, 800), 56)
    return (line([(420, 420), (420, 330), (430, 296), (594, 296), (604, 330), (604, 420)], 54, "url(#l)") + back
            + f'<path d="{fl}" fill="url(#m)" filter="url(#s)"/>')


def a_texteditor():
    sheet = rp([(300, 224), (724, 224), (724, 800), (300, 800)], 64)
    return (f'<path d="{sheet}" fill="url(#l)"/>' + line([(380, 350), (644, 350)], 40, "url(#d)") + line([(380, 450), (600, 450)], 40, "url(#d)")
            + line([(380, 550), (520, 550)], 40, "url(#d)") + f'<path d="{rp([(600,760),(760,600),(804,644),(644,804)],14)}" fill="url(#m)" filter="url(#s)"/>')


def a_calculator():
    out = ""
    cells = [(258, 258, "d", "+"), (520, 258, "d", "-"), (258, 520, "d", "x"), (520, 520, "m", "=")]
    for x, y, f, s in cells:
        out += rect(x, y, 246, 246, 58, f"url(#{f})", 'filter="url(#s)"' if f == "m" else "")
        cx, cy = x + 123, y + 123
        col = "#0E5742" if f == "m" else "url(#l)"
        if s == "+":
            out += line([(cx - 54, cy), (cx + 54, cy)], 34, col) + line([(cx, cy - 54), (cx, cy + 54)], 34, col)
        elif s == "-":
            out += line([(cx - 54, cy), (cx + 54, cy)], 34, col)
        elif s == "x":
            out += line([(cx - 44, cy - 44), (cx + 44, cy + 44)], 34, col) + line([(cx - 44, cy + 44), (cx + 44, cy - 44)], 34, col)
        else:
            out += line([(cx - 54, cy - 24), (cx + 54, cy - 24)], 34, col) + line([(cx - 54, cy + 24), (cx + 54, cy + 24)], 34, col)
    return out


def a_calendar():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="url(#d)"/>' for x in (380, 512) for y in (520, 660))
    return (rect(252, 250, 520, 560, 80, "url(#l)") + f'<path d="{rp([(252,330),(252,250),(772,250),(772,330)],1)}" fill="none"/>'
            + f'<clipPath id="cc"><rect x="252" y="250" width="520" height="560" rx="80"/></clipPath><g clip-path="url(#cc)"><rect x="252" y="250" width="520" height="150" fill="url(#d)"/></g>'
            + rect(346, 206, 64, 110, 32, "url(#m)", 'filter="url(#s)"') + rect(614, 206, 64, 110, 32, "url(#m)", 'filter="url(#s)"')
            + dots + rect(594, 612, 100, 100, 26, "url(#m)", 'filter="url(#s)"'))


def a_clocks():
    return ('<circle cx="512" cy="512" r="296" fill="url(#m)" filter="url(#s)"/><circle cx="512" cy="512" r="226" fill="url(#d)"/>'
            + line([(512, 512), (512, 366)], 46, "url(#l)") + line([(512, 512), (620, 574)], 46, "url(#m)") + '<circle cx="512" cy="512" r="34" fill="url(#l)"/>')


def a_weather():
    cloud = ('<g filter="url(#s)"><rect x="262" y="556" width="520" height="188" rx="94" fill="url(#l)"/>'
             '<circle cx="450" cy="560" r="124" fill="url(#l)"/><circle cx="620" cy="540" r="140" fill="url(#l)"/></g>')
    return '<circle cx="640" cy="360" r="150" fill="url(#m)"/>' + line([(640, 150), (640, 176)], 1, "none") + cloud


def a_contacts():
    return ('<circle cx="512" cy="360" r="130" fill="url(#m)" filter="url(#s)"/>'
            '<path d="M240 800C240 650 360 560 512 560C664 560 784 650 784 800Z" fill="url(#d)"/>'
            '<path d="M240 800C240 700 300 640 360 610L440 800Z" fill="url(#m)" opacity="0"/>')


def a_maps():
    mp = rp([(240, 330), (420, 270), (604, 330), (784, 270), (784, 750), (604, 810), (420, 750), (240, 810)], 40)
    pin = ('M512 790C420 680 396 626 396 540A116 116 0 0 1 628 540C628 626 604 680 512 790Z')
    return (f'<path d="{mp}" fill="url(#d)"/>' + line([(420, 290), (420, 740)], 14, "url(#m)", 'opacity=".4"') + line([(604, 340), (604, 800)], 14, "url(#m)", 'opacity=".4"')
            + f'<path d="{pin}" fill="url(#m)" filter="url(#s)"/><circle cx="512" cy="540" r="46" fill="#0E5742"/>')


def a_characters():
    om = "M300 716H414C340 666 318 596 318 530C318 410 404 336 512 336C620 336 706 410 706 530C706 596 684 666 610 716H724"
    return (rect(232, 232, 560, 560, 120, "url(#d)") + f'<path d="{om}" fill="none" stroke="url(#m)" stroke-width="84" stroke-linecap="round" stroke-linejoin="round" filter="url(#s)"/>')


def a_disks():
    d = rp(flap_pts(190, 834, 600, 720), 50)
    return (rect(190, 330, 644, 390, 80, "url(#d)") + f'<path d="{d}" fill="url(#m)" filter="url(#s)"/>'
            + '<circle cx="272" cy="668" r="20" fill="#0E5742"/>' + line([(340, 668), (440, 668)], 24, "#0E5742", 'opacity=".55"'))


def a_sysmon():
    return (rect(222, 280, 580, 464, 88, "url(#d)")
            + line([(290, 560), (390, 560), (450, 420), (540, 690), (606, 500), (660, 560), (734, 560)], 52, "url(#m)", 'filter="url(#s)"'))


def a_tweaks():
    return (rect(262, 290, 500, 190, 95, "url(#d)") + '<circle cx="357" cy="385" r="72" fill="url(#l)"/>'
            + rect(262, 544, 500, 190, 95, "url(#m)", 'filter="url(#s)"') + '<circle cx="667" cy="639" r="72" fill="#0E5742"/>')


def a_extensions():
    shape = ('<g id="pz"><rect x="300" y="330" width="400" height="400" rx="60"/><circle cx="500" cy="330" r="76"/><circle cx="700" cy="530" r="76"/></g>')
    mask = '<mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><rect width="1024" height="1024" fill="#fff"/><circle cx="300" cy="530" r="62" fill="#000"/></mask>'
    return (f'<defs>{mask}{shape}</defs><g mask="url(#mk)" fill="url(#d)" transform="translate(-2 46)"><use href="#pz"/></g>'
            f'<g mask="url(#mk)" fill="url(#m)" filter="url(#s)" transform="translate(70 -10)"><use href="#pz"/></g>')


def a_videos():
    return rect(220, 284, 584, 456, 84, "url(#d)") + f'<path d="{rp([(424,396),(424,628),(660,512)],30)}" fill="url(#m)" filter="url(#s)"/>'


def a_evince():
    sheet = rp([(300, 224), (724 - 150, 224), (724, 374), (724, 800), (300, 800)], 64)
    fold = rp([(574, 224), (574, 374), (724, 374)], 20)
    band = rp(flap_pts(300, 724, 690, 800), 56)
    return (f'<path d="{sheet}" fill="url(#l)"/><path d="{fold}" fill="url(#d)"/>' + line([(372, 470), (652, 470)], 36, "url(#d)") + line([(372, 560), (560, 560)], 36, "url(#d)")
            + f'<clipPath id="cs"><path d="{sheet}"/></clipPath><g clip-path="url(#cs)"><path d="{band}" fill="url(#m)" filter="url(#s)"/></g>')


def a_snapshot():
    return (rect(396, 262, 232, 120, 50, "url(#d)") + rect(214, 332, 596, 440, 100, "url(#d)")
            + '<circle cx="512" cy="552" r="160" fill="url(#m)" filter="url(#s)"/><circle cx="512" cy="552" r="94" fill="#0E5742"/><circle cx="480" cy="520" r="30" fill="url(#l)"/>')


def a_help():
    return ('<circle cx="512" cy="512" r="296" fill="url(#m)" filter="url(#s)"/>'
            '<path d="M410 430C410 350 614 350 614 440C614 520 512 520 512 596" fill="none" stroke="#0E5742" stroke-width="68" stroke-linecap="round"/>'
            '<circle cx="512" cy="706" r="42" fill="#0E5742"/>')


def a_logs():
    out = rect(222, 262, 580, 500, 90, "url(#d)")
    for y, w in [(392, 330), (512, 250), (632, 300)]:
        out += f'<circle cx="320" cy="{y}" r="32" fill="url(#m)"/>' + rect(396, y - 28, w, 56, 28, "url(#l)")
    return out


def a_font():
    return rect(222, 222, 580, 580, 130, "url(#d)") + line([(330, 700), (512, 320), (694, 700)], 86, "url(#m)", 'filter="url(#s)"') + line([(404, 594), (620, 594)], 56, "url(#l)")


def a_baobab():
    def arc(r, w, a0, a1, f):
        p = lambda a: (512 + r * math.cos(math.radians(a)), 512 + r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = p(a0), p(a1)
        big = 1 if a1 - a0 > 180 else 0
        return f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {big} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="url(#{f})" stroke-width="{w}"/>'
    o = -104
    return (arc(222, 116, o, o + 200, "m") + arc(222, 116, o + 206, o + 290, "d") + arc(222, 116, o + 296, o + 356, "l")
            + arc(96, 70, o, o + 356, "m") + '<circle cx="512" cy="512" r="38" fill="#0E0F10"/>')


APPS = {
    "org.gnome.Nautilus": a_files, "org.gnome.Terminal": a_terminal, "org.gnome.Settings": a_settings, "org.gnome.Software": a_software,
    "org.gnome.TextEditor": a_texteditor, "org.gnome.Calculator": a_calculator, "org.gnome.Calendar": a_calendar, "org.gnome.clocks": a_clocks,
    "org.gnome.Weather": a_weather, "org.gnome.Contacts": a_contacts, "org.gnome.Maps": a_maps, "org.gnome.Characters": a_characters,
    "org.gnome.DiskUtility": a_disks, "org.gnome.SystemMonitor": a_sysmon, "org.gnome.tweaks": a_tweaks, "org.gnome.Extensions": a_extensions,
    "org.gnome.Totem": a_videos, "org.gnome.Evince": a_evince, "org.gnome.Snapshot": a_snapshot, "org.gnome.Yelp": a_help,
    "org.gnome.Logs": a_logs, "org.gnome.font-viewer": a_font, "org.gnome.baobab": a_baobab,
}

INDEX = """[Icon Theme]
Name=Nexonix
Comment=Nexonix Linux icons
Inherits=Adwaita,hicolor
Directories=scalable/apps,scalable/places,scalable/mimetypes,scalable/devices

[scalable/apps]
Size=128
MinSize=8
MaxSize=512
Type=Scalable
Context=Applications

[scalable/places]
Size=128
MinSize=8
MaxSize=512
Type=Scalable
Context=Places

[scalable/mimetypes]
Size=128
MinSize=8
MaxSize=512
Type=Scalable
Context=MimeTypes

[scalable/devices]
Size=128
MinSize=8
MaxSize=512
Type=Scalable
Context=Devices
"""


def build(out):
    icons = {"apps": {}, "places": {}, "mimetypes": {}, "devices": {}}
    for name, g in APPS.items():
        icons["apps"][name] = tile(g())
    for name, fn in PLACES.items():
        icons["places"][name] = place(fn)
    icons["places"]["inode-directory"] = icons["places"]["folder"]
    icons["places"]["user-trash"] = bin_icon(False)
    icons["places"]["user-trash-full"] = bin_icon(True)
    for name, g in MIMES.items():
        icons["mimetypes"][name] = sheet_icon(g())
    for new, old in COPIES.items():
        icons["mimetypes"][new] = icons["mimetypes"][old]
    icons["mimetypes"]["inode-directory"] = icons["places"]["folder"]
    icons["devices"]["drive-harddisk"] = doc(drive_defs(), drive_parts())
    icons["devices"]["drive-removable-media"] = usb()
    icons["devices"]["drive-optical"] = optical()
    root = os.path.join(out, "Nexonix")
    shutil.rmtree(root, ignore_errors=True)
    for ctx, items in icons.items():
        os.makedirs(os.path.join(root, "scalable", ctx))
        for name, svg in items.items():
            with open(os.path.join(root, "scalable", ctx, name + ".svg"), "w", newline="\n") as f:
                f.write(svg)
    with open(os.path.join(root, "index.theme"), "w", newline="\n") as f:
        f.write(INDEX)
    return icons


def preview(icons, path):
    rows = ""
    for bg, fg in (("#0e0f10", "#ebedee"), ("#f5f6f6", "#101213")):
        rows += f'<section style="background:{bg};color:{fg}">'
        for ctx, items in icons.items():
            rows += f"<h2>{ctx}</h2><div class=g>"
            for name in items:
                p = f"Nexonix/scalable/{ctx}/{name}.svg"
                rows += f'<figure><img src="{p}" width="96"><span class=s><img src="{p}" width="32"><img src="{p}" width="16"></span><figcaption>{name}</figcaption></figure>'
            rows += "</div>"
        rows += "</section>"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write('<!DOCTYPE html><meta charset="utf-8"><title>Nexonix icons</title><style>body{margin:0;font:12px system-ui}section{padding:24px}h2{margin:24px 0 8px}'
                '.g{display:flex;flex-wrap:wrap;gap:20px}figure{margin:0;width:128px;display:flex;flex-direction:column;align-items:center;gap:8px}'
                '.s{display:flex;gap:8px;align-items:flex-end}figcaption{text-align:center;word-break:break-all}</style>' + rows)


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            build(tmp)
            diff = filecmp.dircmp(os.path.join(tmp, "Nexonix"), os.path.join(root, "Nexonix"))
            stale = diff.left_only + diff.right_only + diff.diff_files
            for sub in diff.subdirs.values():
                stale += sub.left_only + sub.right_only + sub.diff_files
            if stale:
                sys.exit("Nexonix/ is out of date, run scripts/build.py: " + ", ".join(stale))
        return
    icons = build(root)
    preview(icons, os.path.join(root, "preview.html"))
    print(sum(len(v) for v in icons.values()), "icons")


main()
