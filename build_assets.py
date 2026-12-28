"""assets/*.svg üretir. Metinleri CONFIG'ten değiştir, `python build_assets.py` çalıştır."""
import base64
import json
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape as e

CONFIG = {
    "name": "kahrolurum",
    "title": "Software Developer",
    "tagline": "Building clean, fast and reliable software.",
    "initial": "k",
    "tech": [  # (etiket, icons/ dosya adı, renk) - şablondaki sıra ve renkler
        ("HTML", "html5", "#E34F26"), ("CSS", "css3", "#1572B6"),
        ("JavaScript", "javascript", "#F7DF1E"), ("Node.js", "nodejs", "#339933"),
        ("Python", "python", "#3776AB"), ("PHP", "php", "#777BB4"),
        ("MySQL", "mysql", "#4479A1"), ("MongoDB", "mongodb", "#47A248"),
        ("JSON", "json", "#FFFFFF"), ("Bootstrap", "bootstrap", "#7952B3"),
    ],
    "cards": [  # dosya, başlık, alt metin, simge harfi, vurgu rengi
        ("github", "GitHub", "Follow me on GitHub!", "G", "#e6edf3"),
        ("discord", "Discord", "Add me on Discord!", "D", "#8b9dff"),
    ],
    "activity": ("Currently building", "side projects", "C"),
}
DISCORD_ID = "1532742554921996422"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"
OUT = Path(__file__).parent / "assets"


BODIES = {}


def write(name, body, w, h):
    BODIES[name] = (body, w, h)
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>',
        encoding="utf-8")


def discord_avatar():
    """Discord fotoğrafını base64 olarak döndürür, alınamazsa None."""
    try:
        def get(url):
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "profile-readme"}), timeout=15) as r:
                return r.read()
        u = json.loads(get(f"https://api.lanyard.rest/v1/users/{DISCORD_ID}"))["data"]["discord_user"]
        cols = (u.get("display_name_styles") or {}).get("colors") or []
        if cols:
            CONFIG["name_color"] = f"#{cols[0]:06x}"
        ext = "gif" if u["avatar"].startswith("a_") else "png"
        CONFIG["mime"] = "image/" + ext
        return base64.b64encode(get(f"https://cdn.discordapp.com/avatars/{u['id']}/{u['avatar']}.{ext}?size=128")).decode()
    except Exception:
        # Lanyard kullanıcıyı izlemiyorsa: avatar.png / avatar.jpg dosyasını kullan
        for n in ("avatar.png", "avatar.jpg", "avatar.jpeg"):
            f = Path(__file__).parent / n
            if f.exists():
                return base64.b64encode(f.read_bytes()).decode()
        return None


def name_font():
    f = Path(__file__).parent / "fonts" / "NewRocker.ttf"
    return "@font-face{font-family:'New Rocker';src:url(data:font/ttf;base64," + base64.b64encode(f.read_bytes()).decode() + ")}"


def background(h=300):
    """Koyu, yağmurlu, kırmızı parıltılı arka plan (header için)."""
    import random
    rnd = random.Random(762)
    rain = []
    for _ in range(int(46 * h / 300)):
        x, ln, dur = rnd.uniform(-40, 880), rnd.uniform(14, 34), rnd.uniform(1.1, 2.4)
        op = rnd.uniform(0.12, 0.38)
        rain.append(
            f'<line x1="{x:.0f}" y1="-40" x2="{x-5:.0f}" y2="{-40+ln:.0f}" stroke="#cfd3dc" stroke-opacity="{op:.2f}" stroke-width="1">'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-70 {h + 60}" dur="{dur:.2f}s" begin="-{rnd.uniform(0, 2.4):.2f}s" repeatCount="indefinite"/></line>')
    dots = []
    for _ in range(int(26 * h / 300)):
        x, y, r = rnd.uniform(0, 860), rnd.uniform(0, h), rnd.choice([0.8, 1, 1.2, 1.6, 2.4])
        dots.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff">'
            f'<animate attributeName="opacity" values="0.1;0.85;0.1" dur="{rnd.uniform(2.5, 6):.1f}s" begin="-{rnd.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>')
    img = Path(__file__).parent / "background.jpg"
    if img.exists():
        b64 = base64.b64encode(img.read_bytes()).decode()
        base = (f'<rect width="860" height="{h}" fill="#050507"/>'
                f'<image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="860" height="{h}" preserveAspectRatio="xMidYMid slice" opacity="0.85"/>'
                f'<rect width="860" height="{h}" fill="#000" opacity="0.42"/>'
                f'<rect width="860" height="{h}" fill="url(#rg)" opacity="0.55"/>')
    else:
        base = (f'<rect width="860" height="{h}" fill="url(#bg)"/>'
                f'<rect width="860" height="{h}" filter="url(#fog)" opacity="0.38"/>'
                f'<rect width="860" height="{h}" fill="url(#rg2)"/>'
                f'<rect width="860" height="{h}" fill="url(#rg)"/>')
    return f'''
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0b0e"/><stop offset="1" stop-color="#050507"/></linearGradient>
  <radialGradient id="rg" cx="0.5" cy="1.1" r="0.8"><stop offset="0" stop-color="#e5303c" stop-opacity="0.34"/><stop offset="1" stop-color="#e5303c" stop-opacity="0"/></radialGradient>
  <radialGradient id="rg2" cx="0.75" cy="0.5" r="0.45"><stop offset="0" stop-color="#d11f2e" stop-opacity="0.22"/><stop offset="1" stop-color="#d11f2e" stop-opacity="0"/></radialGradient>
  <radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>
  <filter id="fog" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.006 0.014" numOctaves="4" seed="11"><animate attributeName="baseFrequency" dur="30s" repeatCount="indefinite" values="0.006 0.014;0.008 0.011;0.006 0.014"/></feTurbulence>
    <feColorMatrix values="0 0 0 0 0.62  0 0 0 0 0.62  0 0 0 0 0.66  0 0 0 1.5 -0.6"/>
  </filter>
</defs>
{base}
{"".join(dots)}
{"".join(rain)}
<rect width="860" height="{h}" fill="url(#vg)"/>'''


def header(full=False):
    c = CONFIG
    photo = discord_avatar()
    face = (f'<image href="data:{CONFIG.get("mime", "image/png")};base64,{photo}" x="576" y="86" width="142" height="142" clip-path="url(#ac)"/>'
            if photo else f'<circle cx="647" cy="157" r="71" fill="url(#av)" stroke="#444" stroke-width="2"/>'
            f'<text x="647" y="183" text-anchor="middle" font-family="{FONT}" font-size="76" font-weight="700" fill="#dfe6f5">{e(c["initial"])}</text>')
    frame = "" if full else (
        '<clipPath id="rc"><rect x="0.5" y="0.5" width="859" height="299" rx="12"/></clipPath>'
        f'<g clip-path="url(#rc)">{background()}</g>'
        '<rect x="0.5" y="0.5" width="859" height="299" rx="12" fill="none" stroke="#2d2d2d"/>')
    body = f'''
<defs>
  <style>{name_font()}</style>
  <filter id="cl" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.006 0.012" numOctaves="5" seed="7"><animate attributeName="baseFrequency" dur="24s" repeatCount="indefinite" values="0.006 0.012;0.0075 0.010;0.006 0.012"/></feTurbulence>
    <feColorMatrix values="0 0 0 0 0.75  0 0 0 0 0.75  0 0 0 0 0.78  0 0 0 1.6 -0.55"/>
  </filter>
  <linearGradient id="fd" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff"/><stop offset="0.35" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="ac"><circle cx="647" cy="157" r="71"/></clipPath>
  <mask id="m"><rect width="860" height="300" fill="url(#fd)"/></mask>
  <radialGradient id="av" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="#3b4a6b"/><stop offset="1" stop-color="#12161f"/></radialGradient>
</defs>
{frame}
<text x="72" y="148" font-family="'New Rocker', {FONT}" font-size="54" fill="{c.get("name_color", "#f2f2f2")}">{e(c["name"])}</text>
<text x="72" y="178" font-family="{FONT}" font-size="14" fill="#8a8a8a">{e(c["title"])}</text>
<text x="72" y="210" font-family="{FONT}" font-size="14" fill="#b5b5b5">{e(c["tagline"])}</text>
<circle cx="647" cy="157" r="79" fill="none" stroke="#2c2c2c" stroke-width="2"/>
{face}
<circle cx="647" cy="157" r="71" fill="none" stroke="#444" stroke-width="2"/>'''
    if full:
        return body
    write("header.svg", body, 860, 300)


def section(name, label):
    write(f"sec-{name}.svg", f'''
<text x="0" y="16" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#7d7d7d" letter-spacing="0.6">{e(label.upper())}</text>
<line x1="0" y1="30" x2="690" y2="30" stroke="#2a2a2a"/>''', 690, 34)


def icon(name, color=None):
    """icons/<name>.svg (Devicon) içeriğini döndürür; renk verilirse tek renge boyar."""
    import re
    svg = (Path(__file__).parent / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg.strip())
    return f'<g fill="{color}">{inner}</g>' if color else inner


def tech():
    step, items = 150, CONFIG["tech"]
    total = step * len(items)

    def group(offset):
        out = []
        for i, (label, name, color) in enumerate(items):
            x = offset + i * step
            out.append(
                f'<g transform="translate({x} 14) scale(0.0273)">{icon(name, color)}</g>'
                f'<text x="{x+40}" y="34" font-family="{FONT}" font-size="13" font-weight="600" fill="#a8a8a8">{e(label)}</text>')
        return "".join(out)

    body = f'''
<defs>
  <linearGradient id="ef" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#000"/><stop offset="0.08" stop-color="#fff"/><stop offset="0.92" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
  </linearGradient>
  <mask id="em"><rect width="690" height="56" fill="url(#ef)"/></mask>
</defs>
<rect x="0.5" y="0.5" width="689" height="55" rx="10" fill="#0e0e10" fill-opacity="0.72" stroke="#3a3a3a" stroke-opacity="0.8"/>
<g mask="url(#em)"><g>
  <animateTransform attributeName="transform" type="translate" from="0 0" to="-{total} 0" dur="{len(items)*3}s" repeatCount="indefinite"/>
  {group(0)}{group(total)}{group(total*2)}
</g></g>'''
    write("tech.svg", body, 690, 56)


def card(fname, title, sub, glyph, color):
    write(f"card-{fname}.svg", f'''
<rect x="0.5" y="0.5" width="339" height="65" rx="10" fill="#0e0e10" fill-opacity="0.72" stroke="#3a3a3a" stroke-opacity="0.8"/>
<text x="16" y="29" font-family="{FONT}" font-size="14" font-weight="700" fill="#e6e6e6">{e(title)}</text>
<text x="16" y="49" font-family="{FONT}" font-size="12" fill="#9a9a9a">{e(sub)}</text>
<circle cx="304" cy="33" r="14" fill="none" stroke="{color}" stroke-opacity="0.55"/>
<text x="304" y="38" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{color}">{e(glyph)}</text>''', 340, 66)


def activity():
    t, s, g = CONFIG["activity"]
    photo = CONFIG.get("photo")
    ava = (f'<defs><clipPath id="ak"><circle cx="35" cy="33" r="19"/></clipPath></defs>'
           f'<image href="data:{CONFIG.get("mime", "image/png")};base64,{photo}" x="16" y="14" width="38" height="38" clip-path="url(#ak)"/>'
           if photo else
           f'<circle cx="35" cy="33" r="19" fill="#2a2a30"/>'
           f'<text x="35" y="40" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="#dfe6f5">{e(CONFIG["initial"])}</text>')
    write("activity.svg", f'''
<rect x="0.5" y="0.5" width="689" height="65" rx="10" fill="#0e0e10" fill-opacity="0.72" stroke="#3a3a3a" stroke-opacity="0.8"/>
{ava}
<circle cx="50" cy="48" r="6" fill="#141414"/><circle cx="50" cy="48" r="4" fill="#ed4245"/>
<text x="68" y="31" font-family="'New Rocker', {FONT}" font-size="17" fill="{CONFIG.get("name_color", "#f2f2f2")}">{e(CONFIG["name"])}</text>
<text x="68" y="49" font-family="{FONT}" font-size="12" fill="#9a9a9a">{e(t)} \u00b7 {e(s)}</text>
<g transform="translate(655 33)">
  <circle r="12" fill="none" stroke="#2f2f2f" stroke-width="3"/>
  <path d="M0 -12 A12 12 0 0 1 12 0" fill="none" stroke="#cfcfcf" stroke-width="3" stroke-linecap="round">
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="2.4s" repeatCount="indefinite"/>
  </path>
</g>''', 690, 66)


def nest(name, x, y):
    body, w, h = BODIES[name]
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def full_card():
    H = 740
    parts = [
        f'<defs><clipPath id="fc"><rect x="0.5" y="0.5" width="859" height="{H-1}" rx="12"/></clipPath></defs>',
        f'<g clip-path="url(#fc)">{background(H)}</g>',
        f'<rect x="0.5" y="0.5" width="859" height="{H-1}" rx="12" fill="none" stroke="#2d2d2d"/>',
        header(full=True),
        nest("sec-dev.svg", 85, 332), nest("tech.svg", 85, 372),
        nest("sec-activity.svg", 85, 452), nest("activity.svg", 85, 492),
        nest("sec-contact.svg", 85, 572), nest("card-github.svg", 85, 612), nest("card-discord.svg", 435, 612),
    ]
    write("profile.svg", "".join(parts), 860, H)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    _photo = discord_avatar()
    header()
    CONFIG["photo"] = _photo
    for n, l in [("dev", "Development"), ("activity", "Activity"), ("contact", "Contact")]:
        section(n, l)
    tech()
    for c in CONFIG["cards"]:
        card(*c)
    activity()
    full_card()
    print("ok")
