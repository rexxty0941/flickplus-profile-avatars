#!/usr/bin/env python3
"""Build the original, self-contained SVG avatar library and its public catalog."""

import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OWNER = "rexxty0941"
REPO = "flickplus-profile-avatars"
RAW_ROOT = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/main"

CATEGORIES = {
    "animation": (
        "Animation",
        ["Pip Starling", "Momo Moon", "Tavi Tide", "Kiko Comet", "Lulu Lantern",
         "Bramble Bounce", "Nixie Note", "Rolo Rocket"],
    ),
    "cartoon": (
        "Cartoon-style characters",
        ["Sunny Sidekick", "Doodle Dash", "Mira Mirth", "Bixby Button", "Clover Quirk",
         "Tumble Tinker", "Wiggles", "Pogo Pepper"],
    ),
    "animals": (
        "Animals",
        ["Juniper Fox", "Mochi Cat", "Puddle Otter", "Pipkin Owl", "Clover Rabbit",
         "Maple Bear", "Nori Penguin", "Saffron Tiger"],
    ),
    "fantasy": (
        "Fantasy",
        ["Aster Spellwind", "Fernwood Keeper", "Ember Rune", "Thistle Bard",
         "Moonwell Oracle", "Cinder Dragonfriend", "Willow Warden", "Iris Starglade"],
    ),
    "scifi": (
        "Sci-fi",
        ["Nova Pilot", "Orbit Engineer", "Vega Navigator", "Echo Android", "Sol Rover",
         "Quasar Scout", "Axiom Synth", "Lyra Starshipper"],
    ),
    "gaming": (
        "Gaming-inspired original characters",
        ["Pixel Ranger", "Guildmaster Juno", "Arcade Ace", "Quest Runner",
         "Rune Caster", "Neon Speedster", "Dungeon Diver", "Co-op Captain"],
    ),
    "original": (
        "Original illustrated characters",
        ["Indigo Daydream", "Marigold Maker", "River Song", "Atlas Sketch",
         "Cleo Cloud", "Sage Sunday", "Remy Rooftop", "Tess Wildflower"],
    ),
    "superheroes": (
        "Original superhero-inspired characters",
        ["Aegis Aurora", "Captain Canopy", "Prism Pulse", "Solar Sentinel",
         "Comet Guardian", "Tempest Thread", "Beacon Bright", "Violet Velocity"],
    ),
    "abstract": (
        "Abstract avatars",
        ["Sunrise Loop", "Soft Geometry", "Orbit Bloom", "Color Current",
         "Tangerine Wave", "Quiet Ripple", "Cobalt Shapes", "Peachy Pattern"],
    ),
    "minimalist": (
        "Minimalist avatars",
        ["The Minimalist", "Calm in Blue", "Soft Focus", "Clean Lines",
         "Stillwater", "Simple Joy", "Warm Neutral", "Quiet Green"],
    ),
    "portraits": (
        "Cinematic portraits",
        ["Golden Hour", "After the Rain", "City Lights", "Desert Evening",
         "Midnight Blue", "Sunday Matinee", "Studio Glow", "Coastal Light"],
    ),
}

PALETTES = [
    ("#f2c9b8", "#704b42", "#da755c", "#ffe4a8", "#8c443d"),
    ("#d9b08c", "#342c40", "#567b86", "#f0c478", "#40334f"),
    ("#f3d4c2", "#342b32", "#5e9074", "#e9a1a1", "#394e53"),
    ("#aa715a", "#292b45", "#d18b50", "#91c4c0", "#563b58"),
    ("#e5bd9e", "#553d32", "#7772aa", "#f1d36d", "#554b67"),
    ("#c98e73", "#30282d", "#438b8e", "#e3a9c1", "#4a5269"),
    ("#f0cbb2", "#49302d", "#bc6a53", "#a9c985", "#435b49"),
    ("#8d5c4d", "#2d263c", "#5476a3", "#f0b765", "#443757"),
    ("#ead0bd", "#6a493c", "#7d8fba", "#f0bd85", "#44546d"),
    ("#ba8268", "#302a2f", "#c26773", "#a9d2c5", "#4f405d"),
]

SHAPES = [
    "<circle cx='128' cy='128' r='82' fill='{a}' opacity='.22'/><path d='M34 157 Q128 68 222 157' fill='none' stroke='{b}' stroke-width='13' opacity='.55'/>",
    "<path d='M30 74 Q128 18 226 74 L206 95 Q128 59 50 95Z' fill='{a}' opacity='.5'/><circle cx='194' cy='177' r='20' fill='{b}' opacity='.6'/>",
    "<path d='M-10 153 Q52 99 112 153 T250 153' fill='none' stroke='{a}' stroke-width='20' opacity='.62'/><circle cx='45' cy='50' r='12' fill='{b}'/>",
    "<path d='M128 25 L232 128 128 231 24 128Z' fill='{a}' opacity='.28'/><circle cx='196' cy='54' r='18' fill='{b}' opacity='.7'/>",
]


def svg_start(name, description, background):
    return [
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 256 256' role='img'>",
        f"<title>{name}</title><desc>{description}</desc>",
        f"<defs><linearGradient id='bg' x2='0' y2='1'><stop stop-color='{background[0]}'/><stop offset='1' stop-color='{background[1]}'/></linearGradient>",
        "<radialGradient id='glow'><stop stop-color='#fff' stop-opacity='.58'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></radialGradient></defs>",
        "<rect width='256' height='256' rx='42' fill='url(#bg)'/>",
        "<circle cx='128' cy='91' r='145' fill='url(#glow)'/>",
    ]


def person_svg(name, category, index):
    skin, hair, shirt, accent, shadow = PALETTES[(index * 3 + len(category)) % len(PALETTES)]
    variant = index % 8
    bg_a = ["#d9e8e4", "#f4d8c8", "#d8d9ef", "#d8e8f4"][index % 4]
    bg_b = ["#a9c6bf", "#e5aa9a", "#a9a9d0", "#9dc2da"][index % 4]
    lines = svg_start(name, f"Original illustrated {category} profile avatar.", (bg_a, bg_b))
    lines += [
        f"<circle cx='{42 + index * 17 % 165}' cy='{38 + index * 11 % 38}' r='{12 + index % 14}' fill='{accent}' opacity='.62'/>",
        f"<path d='M0 196 Q52 {166 + index % 22} 89 190 T256 181 V256 H0Z' fill='{shadow}' opacity='.22'/>",
        f"<path d='M43 256 Q47 193 88 180 L128 198 168 180 Q209 194 213 256Z' fill='{shirt}'/>",
        f"<path d='M104 165 H152 V206 Q128 225 104 206Z' fill='{skin}'/>",
        f"<ellipse cx='128' cy='116' rx='{57 if variant % 3 else 52}' ry='{69 if variant % 2 else 64}' fill='{skin}'/>",
        f"<ellipse cx='69' cy='124' rx='10' ry='18' fill='{skin}'/><ellipse cx='187' cy='124' rx='10' ry='18' fill='{skin}'/>",
    ]
    hair_styles = [
        f"<path d='M71 112 Q61 48 128 45 Q198 48 185 116 Q175 91 163 83 Q130 99 83 82Z' fill='{hair}'/>",
        f"<path d='M73 124 Q54 45 128 42 Q202 45 183 124 L174 179 Q161 160 166 100 Q129 77 87 101 Q93 150 81 177Z' fill='{hair}'/>",
        f"<path d='M69 111 Q60 43 128 43 Q192 42 188 109 L169 89 157 66 145 93 131 65 116 93 100 66 90 96Z' fill='{hair}'/>",
        f"<path d='M73 113 Q62 50 128 47 Q194 50 183 113 Q174 90 160 83 Q125 101 82 84Z' fill='{hair}'/><circle cx='81' cy='71' r='16' fill='{hair}'/><circle cx='101' cy='54' r='16' fill='{hair}'/><circle cx='125' cy='50' r='16' fill='{hair}'/><circle cx='149' cy='54' r='16' fill='{hair}'/><circle cx='171' cy='72' r='16' fill='{hair}'/>",
        f"<path d='M76 104 Q80 47 128 45 Q178 47 180 104 Q156 80 128 84 Q100 80 76 104Z' fill='{hair}'/>",
        f"<path d='M79 97 Q90 41 147 51 Q181 58 183 99 Q151 72 120 83 Q98 88 79 97Z' fill='{hair}'/>",
        "",
        f"<path d='M70 115 Q59 48 128 44 Q195 48 186 115 Q168 90 153 85 Q120 96 82 83Z' fill='{hair}'/><path d='M75 91 Q92 63 109 77 L83 103Z' fill='{accent}'/>",
    ]
    lines.append(hair_styles[variant])
    eye_y = 120 + (index % 3 - 1) * 2
    lines += [
        f"<path d='M91 {eye_y} Q101 {eye_y-8} 111 {eye_y}' fill='none' stroke='{shadow}' stroke-width='4' stroke-linecap='round'/>",
        f"<path d='M145 {eye_y} Q155 {eye_y-8} 165 {eye_y}' fill='none' stroke='{shadow}' stroke-width='4' stroke-linecap='round'/>",
        f"<path d='M128 124 Q121 142 131 144' fill='none' stroke='{shadow}' stroke-width='3' stroke-linecap='round'/>",
        f"<path d='M111 {154 + index % 5} Q128 {165 + index % 5} 145 {154 + index % 5}' fill='none' stroke='#9d514e' stroke-width='4' stroke-linecap='round'/>",
    ]
    if category == "Sci-fi":
        lines += [
            f"<path d='M73 111 Q128 89 183 111 L177 133 Q128 119 79 133Z' fill='{accent}' opacity='.82' stroke='#fff' stroke-opacity='.75' stroke-width='3'/>",
            "<circle cx='99' cy='120' r='4' fill='#fff'/><circle cx='157' cy='120' r='4' fill='#fff'/>",
        ]
    elif category == "Gaming-inspired original characters":
        lines += [
            f"<path d='M68 113 Q70 75 96 78 M188 113 Q186 75 160 78' fill='none' stroke='{shadow}' stroke-width='9'/>",
            f"<rect x='54' y='105' width='22' height='34' rx='10' fill='{accent}'/><rect x='180' y='105' width='22' height='34' rx='10' fill='{accent}'/>",
            f"<path d='M119 204 L128 218 137 204' fill='none' stroke='{accent}' stroke-width='5'/>",
        ]
    elif category == "Fantasy":
        lines += [
            f"<path d='M90 74 Q128 13 166 74Z' fill='{accent}'/><circle cx='128' cy='57' r='7' fill='#fff'/>",
            f"<path d='M87 215 Q128 233 169 215' fill='none' stroke='{accent}' stroke-width='5'/>",
        ]
    elif category == "Original superhero-inspired characters":
        lines += [
            f"<path d='M86 180 Q128 210 170 180 L197 256 H59Z' fill='{accent}' opacity='.72'/>",
            f"<path d='M118 201 L128 184 138 201 128 222Z' fill='#fff' opacity='.9'/>",
        ]
    elif category == "Cinematic portraits":
        lines += [
            f"<path d='M41 54 Q128 12 215 54' fill='none' stroke='{accent}' stroke-width='5' opacity='.8'/>",
            f"<circle cx='205' cy='66' r='22' fill='{accent}' opacity='.28'/>",
        ]
    lines += ["</svg>"]
    return "".join(lines)


ANIMALS = [
    ("fox", "#c86b45", "pointy", "long"),
    ("cat", "#70798b", "pointy", "short"),
    ("otter", "#8a6049", "round", "long"),
    ("owl", "#8d6b43", "tuft", "beak"),
    ("rabbit", "#d1a493", "long", "short"),
    ("bear", "#8b6048", "round", "short"),
    ("penguin", "#39485d", "round", "beak"),
    ("tiger", "#d58a45", "pointy", "short"),
]


def animal_svg(name, index):
    species, coat, ears, muzzle = ANIMALS[index % len(ANIMALS)]
    bg = ["#f5d6b8", "#d6e8df", "#d9def3", "#f1dfaa"][index % 4]
    lines = svg_start(name, f"Original illustrated {species} profile avatar.", (bg, "#b7c8c0"))
    if ears == "long":
        lines += [f"<path d='M87 104 Q62 29 94 54 Q111 68 111 105Z M145 105 Q145 66 169 51 Q195 38 169 108Z' fill='{coat}'/>"]
    elif ears == "pointy":
        lines += [f"<path d='M78 108 L72 52 Q100 60 112 100 M144 100 Q156 60 184 52 L178 108Z' fill='{coat}'/>"]
    elif ears == "tuft":
        lines += [f"<path d='M78 110 L69 66 100 88 M156 88 L187 66 178 110 M108 74 Q128 40 148 74Z' fill='{coat}'/>"]
    else:
        lines += [f"<circle cx='91' cy='91' r='22' fill='{coat}'/><circle cx='165' cy='91' r='22' fill='{coat}'/>"]
    lines += [
        f"<path d='M40 256 Q47 176 91 166 L128 183 165 166 Q209 178 216 256Z' fill='{coat}'/>",
        f"<ellipse cx='128' cy='126' rx='65' ry='67' fill='{coat}'/>",
        "<ellipse cx='104' cy='121' rx='8' ry='10' fill='#282a33'/><ellipse cx='152' cy='121' rx='8' ry='10' fill='#282a33'/>",
        "<circle cx='106' cy='118' r='2.5' fill='#fff'/><circle cx='154' cy='118' r='2.5' fill='#fff'/>",
    ]
    if muzzle == "beak":
        lines += ["<path d='M116 132 L140 132 128 151Z' fill='#e9a647'/>"]
    else:
        lines += [
            "<ellipse cx='128' cy='148' rx='31' ry='23' fill='#f4ddca'/>",
            "<path d='M121 143 Q128 137 135 143 Q133 152 128 152 Q123 152 121 143Z' fill='#59464b'/>",
            "<path d='M128 152 Q121 163 114 157 M128 152 Q135 163 142 157' fill='none' stroke='#59464b' stroke-width='3' stroke-linecap='round'/>",
        ]
    if species in ("fox", "tiger"):
        lines += [f"<path d='M91 82 L103 108 116 84 M140 84 L153 108 166 82' fill='none' stroke='#fff0d6' stroke-width='9'/>"]
    if species in ("cat", "tiger", "otter"):
        lines += ["<path d='M98 151 L57 145 M99 160 L59 166 M158 151 L199 145 M157 160 L197 166' stroke='#fff0d6' stroke-width='2'/>"]
    lines += ["</svg>"]
    return "".join(lines)


def abstract_svg(name, index):
    a = ["#ef8c63", "#7187cb", "#66a58c", "#d985a7", "#e6b34f", "#517e9d", "#a581be", "#df7861"][index]
    b = ["#f4d6a5", "#d7d9f1", "#d8e8c9", "#f2d2df", "#f4e3b2", "#cce4e2", "#e6d9ef", "#f0d7bc"][index]
    lines = svg_start(name, "Original abstract geometric profile avatar.", (b, "#fff8ef"))
    lines.append(SHAPES[index % len(SHAPES)].format(a=a, b="#fff"))
    lines += [
        f"<circle cx='128' cy='128' r='{43 + index % 4 * 5}' fill='{a}' opacity='.93'/>",
        f"<path d='M{80 + index % 3 * 8} {127 - index % 4 * 5} Q128 {72 + index % 5 * 4} {177 - index % 7 * 4} 128 Q128 {184 - index % 3 * 8} {80 + index % 3 * 8} 127Z' fill='{b}' opacity='.9'/>",
        f"<circle cx='{101 + index % 4 * 9}' cy='{102 + index % 3 * 10}' r='8' fill='{a}'/>",
        f"<path d='M{138 - index % 4 * 5} 149 Q153 136 166 149' fill='none' stroke='{a}' stroke-width='7' stroke-linecap='round'/>",
        f"<circle cx='53' cy='198' r='8' fill='{a}'/><circle cx='205' cy='67' r='11' fill='{a}' opacity='.8'/>",
        "</svg>",
    ]
    return "".join(lines)


def minimalist_svg(name, index):
    background = ["#e8ddd0", "#d9e2e8", "#e6e1d6", "#d9e5d6"][index % 4]
    skin, hair, shirt, accent, _ = PALETTES[index % len(PALETTES)]
    lines = svg_start(name, "Original minimalist portrait profile avatar.", (background, "#f7f4ed"))
    lines += [
        f"<circle cx='128' cy='122' r='79' fill='{accent}' opacity='.45'/>",
        f"<path d='M47 256 Q52 190 128 184 Q204 190 209 256Z' fill='{shirt}'/>",
        f"<ellipse cx='128' cy='121' rx='46' ry='57' fill='{skin}'/>",
        f"<path d='M82 112 Q81 60 128 60 Q177 60 174 112 Q154 89 128 91 Q105 91 82 112Z' fill='{hair}'/>",
        "<circle cx='111' cy='122' r='3' fill='#454149'/><circle cx='145' cy='122' r='3' fill='#454149'/>",
        "<path d='M118 148 Q128 153 138 148' fill='none' stroke='#a2635b' stroke-width='3' stroke-linecap='round'/>",
        f"<path d='M112 187 L128 208 144 187' fill='none' stroke='{accent}' stroke-width='5'/>",
        "</svg>",
    ]
    return "".join(lines)


def main():
    entries = []
    for slug, (label, names) in CATEGORIES.items():
        folder = ROOT / "avatars" / slug
        folder.mkdir(parents=True, exist_ok=True)
        for index, name in enumerate(names):
            avatar_id = f"{slug}-{index + 1:02d}"
            description = (
                animal_svg(name, index) if slug == "animals"
                else abstract_svg(name, index) if slug == "abstract"
                else minimalist_svg(name, index) if slug == "minimalist"
                else person_svg(name, label, index)
            )
            path = f"avatars/{slug}/{avatar_id}.svg"
            (ROOT / path).write_text(description, encoding="utf-8")
            ET.fromstring(description)
            entries.append({
                "id": avatar_id,
                "name": name,
                "category": label,
                "image": f"{RAW_ROOT}/{path}",
                "path": path,
                "format": "svg",
                "source": "Original artwork generated for Flick+ Profile Avatars; see tools/generate_avatars.py.",
                "license": "CC0-1.0",
                "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            })

    manifest_dir = ROOT / "manifest"
    manifest_dir.mkdir(exist_ok=True)
    (manifest_dir / "avatars.json").write_text(
        json.dumps({"schema_version": 1, "count": len(entries), "avatars": entries}, indent=2) + "\n",
        encoding="utf-8",
    )

    category_options = "\n".join(
        f'<option value="{label}">{label}</option>' for label, _ in CATEGORIES.values()
    )
    index_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Browse original, CC0 profile avatars for Flick+.">
  <title>Flick+ Profile Avatar Gallery</title>
  <style>
    :root {{ color-scheme: dark; font-family: Inter, ui-sans-serif, system-ui, sans-serif; background:#101116; color:#f5f4f7; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; }}
    header {{ padding:40px max(24px,calc((100vw - 1200px)/2)) 24px; background:linear-gradient(125deg,#282037,#151820 65%,#203039); }}
    h1 {{ margin:0 0 8px; font-size:clamp(28px,5vw,46px); letter-spacing:-.04em; }}
    header p {{ margin:0; color:#c3bfce; }}
    main {{ max-width:1200px; margin:auto; padding:24px; }}
    .tools {{ display:flex; flex-wrap:wrap; gap:12px; align-items:center; margin-bottom:22px; }}
    input,select {{ min-height:42px; border:1px solid #3c3d49; border-radius:10px; background:#1b1c24; color:#fff; padding:0 13px; font:inherit; }}
    input {{ flex:1 1 230px; }} select {{ flex:0 1 280px; }}
    #count {{ color:#aaa7b5; font-size:14px; }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(145px,1fr)); gap:16px; }}
    figure {{ margin:0; overflow:hidden; border:1px solid #30313b; border-radius:14px; background:#191a21; }}
    figure img {{ display:block; width:100%; aspect-ratio:1; object-fit:cover; background:#272833; }}
    figcaption {{ padding:10px 11px 12px; }}
    figcaption strong {{ display:block; font-size:14px; }}
    figcaption span {{ display:block; margin-top:4px; color:#aaa7b5; font-size:12px; }}
    .error {{ padding:20px; color:#ffb4a9; }}
    footer {{ padding:30px 0 12px; color:#aaa7b5; font-size:13px; }}
    a {{ color:#d5b9ff; }}
    @media (max-width:520px) {{ .grid {{ grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; }} }}
  </style>
</head>
<body>
  <header><h1>Flick+ Avatars</h1><p>Original, square profile artwork. Choose a character that feels like you.</p></header>
  <main>
    <div class="tools">
      <input id="search" type="search" placeholder="Search avatars" aria-label="Search avatars">
      <select id="category" aria-label="Filter by category"><option value="">All categories</option>{category_options}</select>
      <span id="count" aria-live="polite">Loading gallery…</span>
    </div>
    <section id="gallery" class="grid" aria-label="Avatar gallery"></section>
    <footer>All illustrations are original and dedicated to the public domain under <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>. <a href="manifest/avatars.json">JSON manifest</a> · <a href="README.md">Integration and licensing</a>.</footer>
  </main>
  <script>
    const gallery = document.querySelector('#gallery');
    const search = document.querySelector('#search');
    const category = document.querySelector('#category');
    const count = document.querySelector('#count');
    let avatars = [];
    function render() {{
      const q = search.value.trim().toLowerCase();
      const visible = avatars.filter(item =>
        (!category.value || item.category === category.value) &&
        (!q || (item.name + ' ' + item.category).toLowerCase().includes(q))
      );
      gallery.replaceChildren(...visible.map(item => {{
        const card = document.createElement('figure');
        const img = document.createElement('img');
        img.src = item.path;
        img.alt = item.name;
        img.loading = 'lazy';
        img.width = 256;
        img.height = 256;
        const caption = document.createElement('figcaption');
        const title = document.createElement('strong');
        title.textContent = item.name;
        const label = document.createElement('span');
        label.textContent = item.category;
        caption.append(title, label);
        card.append(img, caption);
        return card;
      }}));
      count.textContent = `${{visible.length}} of ${{avatars.length}} avatars`;
    }}
    search.addEventListener('input', render);
    category.addEventListener('change', render);
    fetch('manifest/avatars.json').then(response => {{
      if (!response.ok) throw new Error(`Manifest request failed (${{response.status}})`);
      return response.json();
    }}).then(data => {{
      avatars = data.avatars;
      render();
    }}).catch(error => {{
      count.textContent = 'Gallery could not load';
      gallery.innerHTML = `<p class="error"></p>`;
      gallery.querySelector('.error').textContent = error.message;
    }});
  </script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Generated {len(entries)} validated original SVG avatars.")


if __name__ == "__main__":
    main()
