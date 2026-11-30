#!/usr/bin/env python3
"""Build the 29 Nov 2026 'World in One Day' front page — v7 entry.

Deterministic: single self-contained HTML (1024x1024, kit cap) rendered
with the epic-infographics bundled scripts (check.mjs preflight,
render.mjs --width 1024 --height 1024 --scale 1).
All 11 card illustrations are original flat vector SVG drawn here — no
photos, no copied art. The dotted world map is generated from coarse
continent polygons (point-in-polygon dot fill) with numbered pins from
stories29.PINS. Any recount mismatch raises instead of building.
"""
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stories29 as S

# ---------------------------------------------------------------- map ----
# Coarse continent polygons in (lon, lat). Equirectangular projection:
# x = (lon + 170) / 360 * MAP_W, y = (85 - lat) / 145 * MAP_H.
MAP_W, MAP_H = 330, 200
CONTINENTS = [
    # North America
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16),
     (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-80, 8), (-77, 7), (-79, 9),
     (-84, 13), (-88, 18), (-91, 19), (-96, 19), (-97, 26), (-93, 30),
     (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40),
     (-70, 42), (-68, 44), (-65, 45), (-60, 47), (-55, 47), (-53, 50),
     (-56, 52), (-60, 55), (-64, 58), (-68, 58), (-72, 62), (-78, 62),
     (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
     (-155, 71), (-165, 68)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
     (-20, 74), (-25, 76), (-35, 77), (-50, 76), (-58, 74), (-62, 70)],
    # South America
    [(-77, 7), (-75, 10), (-72, 12), (-64, 10), (-60, 8), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-41, -22), (-48, -27), (-52, -33),
     (-57, -38), (-62, -41), (-65, -45), (-68, -50), (-69, -52), (-71, -54),
     (-73, -50), (-73, -44), (-72, -37), (-71, -30), (-70, -23), (-70, -18),
     (-75, -15), (-77, -12), (-80, -6), (-81, -4), (-80, 1), (-77, 4)],
    # Africa
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (25, 32), (30, 31), (32, 31), (34, 28), (35, 23),
     (37, 18), (39, 15), (43, 12), (48, 11), (51, 12), (46, 5), (41, 0),
     (40, -5), (40, -10), (36, -18), (33, -26), (28, -33), (20, -35),
     (17, -32), (14, -22), (12, -17), (13, -12), (9, -1), (9, 4), (-8, 5),
     (-13, 8), (-17, 12)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
     (0, 51), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
     (12, 66), (18, 69), (25, 71), (30, 70), (32, 68), (35, 66), (40, 68),
     (44, 68), (48, 66), (50, 69), (55, 68), (60, 69), (68, 73), (73, 72),
     (75, 70), (68, 66), (60, 64), (55, 60), (50, 58), (45, 55), (40, 52),
     (38, 48), (35, 45), (30, 45), (28, 44), (23, 40), (20, 40), (18, 42),
     (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36)],
    # Asia (Turkey eastward, Arctic coast, Pacific coast, SE Asia, India, Arabia)
    [(30, 70), (35, 66), (40, 68), (45, 68), (50, 69), (55, 68), (60, 69),
     (68, 73), (75, 72), (80, 73), (90, 75), (100, 77), (110, 74), (120, 73),
     (130, 72), (140, 72), (150, 70), (158, 69), (162, 66), (170, 66),
     (178, 65), (178, 62), (170, 60), (162, 58), (158, 52), (150, 59),
     (142, 55), (142, 50), (140, 45), (135, 43), (130, 42), (127, 40),
     (126, 38), (122, 38), (120, 35), (122, 30), (120, 25), (115, 22),
     (110, 20), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10), (97, 15),
     (94, 17), (92, 21), (90, 22), (86, 20), (82, 17), (80, 13), (77, 8),
     (75, 12), (72, 20), (68, 22), (66, 25), (62, 25), (58, 26), (56, 27),
     (54, 26), (52, 25), (50, 26), (48, 30), (48, 29), (50, 29), (54, 28),
     (56, 26), (57, 25), (58, 23), (55, 17), (52, 15), (48, 14), (44, 13),
     (42, 15), (40, 20), (39, 21), (35, 28), (34, 31), (36, 36), (30, 36),
     (27, 37), (26, 38), (23, 36), (22, 37), (20, 40), (18, 42), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 40), (5, 42), (10, 44), (15, 45),
     (20, 45), (23, 46), (28, 46), (30, 48), (32, 50), (35, 52), (38, 55),
     (40, 58), (42, 62), (40, 65), (35, 68)],
    # Australia
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    # Borneo / Sumatra / Java / New Guinea / Japan / UK / NZ / Madagascar
    [(109, 1), (111, 3), (114, 4), (117, 6), (119, 1), (117, -2), (114, -3),
     (110, -3)],
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (103, -5), (100, -1),
     (97, 3)],
    [(105, -6), (108, -7), (112, -7), (114, -8), (111, -8), (107, -8)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (143, -8), (138, -8), (134, -4), (131, -2)],
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (141, 39),
     (141, 41), (143, 42), (145, 44), (142, 45), (140, 42), (139, 38),
     (137, 36), (135, 34), (132, 33)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -37), (174, -35),
     (173, -35), (171, -37), (168, -40), (166, -44)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25),
     (43, -21), (43, -17)],
]


def _inside(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and \
                (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def _proj(lon, lat):
    return ((lon + 170.0) / 360.0 * MAP_W, (85.0 - lat) / 145.0 * MAP_H)


def _relax(points, min_d=21.0, iters=400):
    """Deterministic spread: push overlapping pins apart, spring back to
    their true positions. Returns final positions in the same order."""
    pos = [list(p) for p in points]
    n = len(pos)
    for _ in range(iters):
        for i in range(n):
            for j in range(i + 1, n):
                dx = pos[j][0] - pos[i][0]
                dy = pos[j][1] - pos[i][1]
                d = (dx * dx + dy * dy) ** 0.5
                if d < min_d:
                    if d < 0.01:
                        dx, dy, d = 1.0, 0.0, 1.0
                    push = (min_d - d) / 2.0
                    ux, uy = dx / d, dy / d
                    pos[i][0] -= ux * push
                    pos[i][1] -= uy * push
                    pos[j][0] += ux * push
                    pos[j][1] += uy * push
        for k in range(n):
            pos[k][0] += (points[k][0] - pos[k][0]) * 0.02
            pos[k][1] += (points[k][1] - pos[k][1]) * 0.02
            pos[k][0] = max(10.0, min(MAP_W - 10.0, pos[k][0]))
            pos[k][1] = max(8.0, min(MAP_H - 8.0, pos[k][1]))
    return pos


def map_svg():
    """Dotted world map + 11 numbered pins (cards 1-11 only, big and
    readable) + 36 small unnumbered dots (ALSO stories 12-47, region
    colour, at their true positions). v9: Juri 4 + 8 + 10 all called
    the 47-numbered-pin map an unreadable clump, so only the picture
    cards carry numbers now — the legend already reads 'numbers match
    pictures 1-11'. Numbered pins are spread by deterministic
    relaxation; a leader line + dot marks each pin's true position."""
    polys = [[_proj(lon, lat) for lon, lat in poly] for poly in CONTINENTS]
    dots = []
    step = 6.0
    y = step / 2
    while y < MAP_H:
        x = step / 2
        while x < MAP_W:
            if any(_inside(x, y, p) for p in polys):
                dots.append('<circle cx="%.1f" cy="%.1f" r="1.15" fill="#93a1ab"/>'
                            % (x, y))
            x += step
        y += step
    region_colour = {name: colour for name, _, colour in S.REGIONS}
    name_map = {"Europe": "EUROPE", "North America": "N. AMERICA",
                "Middle East": "MID. EAST", "East & SE Asia": "E & SE ASIA",
                "Latin America": "LAT. AM.", "Global": "GLOBAL",
                "South Asia": "S. ASIA", "Sub-Saharan Africa": "SUB-SAH.",
                "Oceania": "OCEANIA", "North Africa": "N. AFR"}
    numbered = [(num, lat, lon, region) for num, lat, lon, region in S.PINS
                if num <= 11]
    also = [(num, lat, lon, region) for num, lat, lon, region in S.PINS
            if num > 11]
    assert len(numbered) == 11 and len(also) == 36, "pin split"
    true_pos = []
    for num, lat, lon, region in numbered:
        px, py = _proj(lon, lat)
        true_pos.append((px, py))
    final_pos = _relax(true_pos, min_d=26.0, iters=400)
    leaders = []
    pins = []
    for (num, lat, lon, region), (tx, ty), (px, py) in \
            zip(numbered, true_pos, final_pos):
        colour = region_colour[name_map[region]]
        moved = ((px - tx) ** 2 + (py - ty) ** 2) ** 0.5
        if moved > 3.0:
            leaders.append(
                '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#5a5a5a" '
                'stroke-width="1" opacity="0.6"/>'
                % (tx, ty, px, py))
            leaders.append(
                '<circle cx="%.1f" cy="%.1f" r="2" fill="%s"/>'
                % (tx, ty, colour))
        pins.append(
            '<g><circle cx="%.1f" cy="%.1f" r="10" fill="%s" stroke="#fff" '
            'stroke-width="1.4"/><text x="%.1f" y="%.1f" font-family="Libre Franklin,'
            'sans-serif" font-size="10.5" font-weight="700" fill="#fff" '
            'text-anchor="middle" dominant-baseline="central">%d</text></g>'
            % (px, py, colour, px, py + 0.5, num))
    # ALSO stories: small unnumbered dots at their true positions.
    # #20 Gaza shares card #10's spot; #37/#38 London share #22's:
    # offset them so the dots stay visible instead of stacking.
    also_dots = []
    for num, lat, lon, region in also:
        px, py = _proj(lon, lat)
        if num == 20:
            px += 13
            py -= 11
        if num == 37:
            px += 13
            py -= 11
        if num == 38:
            px -= 13
            py += 11
        colour = region_colour[name_map[region]]
        also_dots.append(
            '<circle cx="%.1f" cy="%.1f" r="2.4" fill="%s" stroke="#fff" '
            'stroke-width="0.6"/>' % (px, py, colour))
    return ('<svg viewBox="0 0 %d %d" width="100%%" height="100%%" '
            'xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-label="Dotted world map: numbered pins 1 to 11 for the picture cards; small dots mark the other 36 stories">%s%s%s%s</svg>'
            % (MAP_W, MAP_H, "".join(dots), "".join(leaders),
               "".join(also_dots), "".join(pins))), len(dots)



# ------------------------------------------------------- illustrations ----
# Original flat vector scenes, viewBox 0 0 340 62. No photos, no copied art.
def ill(n):
    if n == 1:  # Spain — parliament seat bar: PP 132 / PSOE 116 / VOX 52 / other 50
        # Stacked bar over 350 seats (x 10..330); dashed tick at 176 = majority.
        # No text inside the SVG (numbers live in the card headline/deck/tag).
        return ('<rect width="340" height="62" fill="#eef2f5"/>'
                '<rect y="46" width="340" height="16" fill="#d8c9a8"/>'
                '<rect x="10" y="18" width="121" height="18" fill="#1f4e79"/>'
                '<rect x="131" y="18" width="106" height="18" fill="#b00020"/>'
                '<rect x="237" y="18" width="48" height="18" fill="#2e7d32"/>'
                '<rect x="285" y="18" width="45" height="18" fill="#9aa5ad"/>'
                '<line x1="171" y1="12" x2="171" y2="42" stroke="#141414" stroke-width="2" stroke-dasharray="4 3"/>'
                '<circle cx="171" cy="12" r="3" fill="#141414"/>'
                '<rect x="10" y="40" width="10" height="5" fill="#1f4e79"/>'
                '<rect x="131" y="40" width="10" height="5" fill="#b00020"/>'
                '<rect x="237" y="40" width="10" height="5" fill="#2e7d32"/>'
                '<rect x="285" y="40" width="10" height="5" fill="#9aa5ad"/>'
                '<rect x="150" y="52" width="40" height="8" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="166" y="49" width="8" height="5" fill="#fff" stroke="#9aa5ad"/>'
                '<rect x="168" y="46" width="4" height="4" fill="#f2c200"/>'
                '<g><line x1="306" y1="6" x2="306" y2="46" stroke="#5a5148" stroke-width="2"/>'
                '<rect x="306" y="6" width="26" height="14" fill="#f2c200"/>'
                '<rect x="306" y="6" width="26" height="4" fill="#b00020"/>'
                '<rect x="306" y="16" width="26" height="4" fill="#b00020"/></g>')
    if n == 2:  # Pakistan — cargo plane, troops, Riyadh skyline, intercepts
        return ('<rect width="340" height="62" fill="#efe3c2"/>'
                '<rect y="46" width="340" height="16" fill="#cbb98d"/>'
                '<path d="M40 18 L120 18 L132 22 L120 26 L40 26 Z" fill="#3a4450"/>'
                '<path d="M70 18 L78 8 L86 18 Z" fill="#3a4450"/>'
                '<path d="M96 26 L104 34 L110 26 Z" fill="#3a4450"/>'
                '<g><rect x="228" y="26" width="14" height="20" fill="#8a7a5c"/>'
                '<rect x="246" y="18" width="12" height="28" fill="#8a7a5c"/>'
                '<path d="M252 18 L258 6 L264 18 Z" fill="#8a7a5c"/>'
                '<rect x="262" y="30" width="16" height="16" fill="#8a7a5c"/></g>'
                '<path d="M150 44 Q180 18 215 20" stroke="#d97b29" stroke-width="2" fill="none"/>'
                '<path d="M160 46 Q190 26 222 26" stroke="#d97b29" stroke-width="2" fill="none"/>'
                '<circle cx="215" cy="20" r="3" fill="#e8a33d"/>'
                '<g fill="#2e5d33"><circle cx="150" cy="40" r="3.5"/><rect x="147" y="43" width="7" height="9" rx="1.5"/>'
                '<circle cx="164" cy="40" r="3.5"/><rect x="161" y="43" width="7" height="9" rx="1.5"/>'
                '<circle cx="178" cy="40" r="3.5"/><rect x="175" y="43" width="7" height="9" rx="1.5"/>'
                '<circle cx="192" cy="40" r="3.5"/><rect x="189" y="43" width="7" height="9" rx="1.5"/></g>')
    if n == 3:  # Hormuz — tanker at dawn, smoke, strait cliffs
        return ('<rect width="340" height="62" fill="#f6cf8a"/>'
                '<rect y="34" width="340" height="28" fill="#2e6e8e"/>'
                '<circle cx="40" cy="14" r="9" fill="#e8a33d"/>'
                '<path d="M0 34 L28 14 L52 34 Z" fill="#7a6a55"/>'
                '<path d="M292 34 L316 10 L340 34 Z" fill="#7a6a55"/>'
                '<path d="M58 34 L288 34 L276 50 L70 50 Z" fill="#1f2a33"/>'
                '<rect x="66" y="24" width="60" height="10" fill="#3a4450"/>'
                '<rect x="72" y="26" width="10" height="8" fill="#b3541e"/>'
                '<rect x="86" y="26" width="10" height="8" fill="#2e7d32"/>'
                '<rect x="100" y="26" width="10" height="8" fill="#b8860b"/>'
                '<rect x="238" y="20" width="10" height="14" fill="#7a2020"/>'
                '<circle cx="120" cy="18" r="5" fill="#5a5a5a" opacity="0.85"/>'
                '<circle cx="128" cy="10" r="7" fill="#5a5a5a" opacity="0.7"/>'
                '<circle cx="140" cy="4" r="6" fill="#5a5a5a" opacity="0.55"/>'
                '<circle cx="248" cy="14" r="5" fill="#3a3a3a" opacity="0.85"/>'
                '<circle cx="256" cy="6" r="6" fill="#3a3a3a" opacity="0.6"/>')
    if n == 4:  # Zelensky — figure at a lectern, microphones, blue-yellow backdrop
        return ('<rect width="340" height="62" fill="#dceaf5"/>'
                '<rect x="0" y="0" width="170" height="62" fill="#2f6db3"/>'
                '<rect x="170" y="0" width="170" height="62" fill="#f2c200"/>'
                '<rect x="150" y="40" width="40" height="22" fill="#7a5a33"/>'
                '<rect x="146" y="36" width="48" height="5" fill="#5a4020"/>'
                '<circle cx="170" cy="24" r="8" fill="#e8b98a"/>'
                '<path d="M156 40 L160 30 L180 30 L184 40 Z" fill="#1f2a44"/>'
                '<line x1="158" y1="36" x2="150" y2="24" stroke="#1f2a33" stroke-width="1.6"/>'
                '<circle cx="150" cy="22" r="3" fill="#1f2a33"/>'
                '<line x1="170" y1="36" x2="170" y2="22" stroke="#1f2a33" stroke-width="1.6"/>'
                '<circle cx="170" cy="20" r="3" fill="#1f2a33"/>'
                '<line x1="182" y1="36" x2="190" y2="24" stroke="#1f2a33" stroke-width="1.6"/>'
                '<circle cx="190" cy="22" r="3" fill="#1f2a33"/>'
                '<g><circle cx="40" cy="34" r="4" fill="#e8b98a"/><rect x="36" y="38" width="9" height="12" rx="2" fill="#33475c"/>'
                '<circle cx="60" cy="34" r="4" fill="#c98d64"/><rect x="56" y="38" width="9" height="12" rx="2" fill="#7a4a21"/>'
                '<circle cx="280" cy="34" r="4" fill="#e8b98a"/><rect x="276" y="38" width="9" height="12" rx="2" fill="#2e7d32"/>'
                '<circle cx="300" cy="34" r="4" fill="#c98d64"/><rect x="296" y="38" width="9" height="12" rx="2" fill="#5a5a5a"/></g>')
    if n == 5:  # Kohlu — mountain road, truck of miners, mine entrance (non-graphic)
        return ('<rect width="340" height="62" fill="#e8d9b8"/>'
                '<path d="M0 34 L60 8 L120 34 Z" fill="#8a7a5c"/>'
                '<path d="M48 14 L60 8 L72 14 L66 18 L54 18 Z" fill="#e8eef2"/>'
                '<path d="M90 34 L160 4 L230 34 Z" fill="#7a6a4f"/>'
                '<path d="M148 10 L160 4 L172 10 L166 14 L154 14 Z" fill="#e8eef2"/>'
                '<path d="M210 34 L270 12 L330 34 Z" fill="#8a7a5c"/>'
                '<path d="M0 44 L340 44 L340 62 L0 62 Z" fill="#6f7f57"/>'
                '<path d="M0 44 Q170 36 340 44 L340 62 L0 62 Z" fill="#5d6e4a"/>'
                '<g><rect x="40" y="34" width="52" height="12" rx="2" fill="#3a4450"/>'
                '<rect x="40" y="26" width="18" height="9" rx="2" fill="#3a4450"/>'
                '<rect x="46" y="28" width="8" height="6" fill="#bcd2e0"/>'
                '<circle cx="50" cy="48" r="3.4" fill="#1f2a33"/><circle cx="82" cy="48" r="3.4" fill="#1f2a33"/>'
                '<circle cx="64" cy="30" r="2.6" fill="#e8b98a"/><circle cx="74" cy="30" r="2.6" fill="#c98d64"/></g>'
                '<g><path d="M250 44 L262 24 L274 44 Z" fill="#2e2a26"/>'
                '<rect x="258" y="34" width="8" height="10" fill="#f2c200"/></g>'
                '<g fill="#f2c200"><circle cx="310" cy="12" r="2"/><circle cx="322" cy="18" r="1.6"/><circle cx="300" cy="20" r="1.6"/></g>')
    if n == 6:  # W. Kordofan — drone over a savanna road, vehicle, acacia (non-graphic)
        return ('<rect width="340" height="62" fill="#f2d8a0"/>'
                '<circle cx="310" cy="12" r="9" fill="#e8a33d"/>'
                '<path d="M0 44 Q170 36 340 44 L340 62 L0 62 Z" fill="#b98d4f"/>'
                '<path d="M0 50 L340 50 L340 62 L0 62 Z" fill="#8a6a3a"/>'
                '<g><rect x="150" y="12" width="40" height="6" rx="3" fill="#3a4450"/>'
                '<circle cx="150" cy="15" r="5" fill="none" stroke="#3a4450" stroke-width="1.4"/>'
                '<circle cx="190" cy="15" r="5" fill="none" stroke="#3a4450" stroke-width="1.4"/>'
                '<rect x="168" y="18" width="4" height="6" fill="#3a4450"/>'
                '<circle cx="170" cy="26" r="2" fill="#b00020"/></g>'
                '<path d="M150 30 L170 44 M190 30 L170 44" stroke="#b00020" stroke-width="1.2" stroke-dasharray="3 2" opacity="0.7"/>'
                '<g><rect x="60" y="34" width="44" height="12" rx="3" fill="#7a4a21"/>'
                '<rect x="66" y="27" width="20" height="8" rx="2" fill="#7a4a21"/>'
                '<rect x="68" y="29" width="7" height="5" fill="#bcd2e0"/>'
                '<circle cx="72" cy="48" r="3.4" fill="#1f2a33"/><circle cx="94" cy="48" r="3.4" fill="#1f2a33"/></g>'
                '<g><rect x="252" y="30" width="4" height="16" fill="#5a4020"/>'
                '<ellipse cx="254" cy="28" rx="22" ry="6" fill="#5d7a3a"/>'
                '<ellipse cx="240" cy="32" rx="12" ry="4" fill="#6f8f45"/></g>'
                '<g><circle cx="300" cy="40" r="3" fill="#e8b98a"/><rect x="297" y="43" width="7" height="9" rx="1.5" fill="#b00020"/>'
                '<circle cx="316" cy="40" r="3" fill="#c98d64"/><rect x="313" y="43" width="7" height="9" rx="1.5" fill="#33475c"/></g>')
    if n == 7:  # Israel — two figures at a table, Tel Aviv window, clock
        return ('<rect width="340" height="62" fill="#e8e0d0"/>'
                '<rect x="18" y="8" width="120" height="34" fill="#bcd2e0" stroke="#8a7a5c"/>'
                '<g fill="#5a6b7a"><rect x="26" y="30" width="10" height="12"/><rect x="40" y="24" width="12" height="18"/>'
                '<rect x="56" y="30" width="10" height="12"/><rect x="96" y="22" width="10" height="20"/>'
                '<path d="M101 22 L106 10 L111 22 Z"/></g>'
                '<rect x="150" y="44" width="150" height="6" fill="#7a5a33"/>'
                '<rect x="156" y="50" width="6" height="12" fill="#5a4020"/>'
                '<rect x="288" y="50" width="6" height="12" fill="#5a4020"/>'
                '<g><circle cx="190" cy="28" r="6" fill="#e8b98a"/><path d="M178 50 L182 36 L198 36 L202 50 Z" fill="#1f2a44"/>'
                '<circle cx="262" cy="28" r="6" fill="#c98d64"/><path d="M250 50 L254 36 L270 36 L274 50 Z" fill="#5a5a5a"/></g>'
                '<circle cx="322" cy="14" r="8" fill="#fff" stroke="#8a7a5c"/>'
                '<line x1="322" y1="14" x2="322" y2="8" stroke="#1f2a33" stroke-width="1.4"/>'
                '<line x1="322" y1="14" x2="326" y2="17" stroke="#1f2a33" stroke-width="1.4"/>')
    if n == 8:  # Swiss — ballot box, flag, Alps
        return ('<rect width="340" height="62" fill="#dceaf5"/>'
                '<path d="M0 44 L60 10 L110 44 Z" fill="#7a9ab0"/>'
                '<path d="M48 18 L60 10 L72 18 L66 22 L54 22 Z" fill="#ffffff"/>'
                '<path d="M180 44 L250 6 L320 44 Z" fill="#8fa9bd"/>'
                '<path d="M236 14 L250 6 L264 14 L258 18 L242 18 Z" fill="#ffffff"/>'
                '<rect y="44" width="340" height="18" fill="#5d8a5a"/>'
                '<rect x="120" y="26" width="48" height="24" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="140" y="32" width="8" height="16" fill="#b00020"/>'
                '<rect x="134" y="36" width="20" height="6" fill="#b00020"/>'
                '<g><line x1="300" y1="10" x2="300" y2="50" stroke="#5a5148" stroke-width="2"/>'
                '<rect x="300" y="10" width="22" height="22" fill="#b00020"/>'
                '<rect x="309" y="14" width="4" height="14" fill="#fff"/>'
                '<rect x="304" y="19" width="14" height="4" fill="#fff"/></g>')
    if n == 9:  # OPEC+ — pumpjack, oil barrels, meeting table with flags
        return ('<rect width="340" height="62" fill="#dce8f0"/>'
                '<circle cx="308" cy="12" r="9" fill="#e8a33d"/>'
                '<rect y="44" width="340" height="18" fill="#c9bda8"/>'
                '<g stroke="#3a4450" stroke-width="2.4" fill="none">'
                '<path d="M40 44 L58 14 L76 44 Z"/>'
                '<line x1="58" y1="14" x2="96" y2="22"/>'
                '<line x1="96" y1="22" x2="96" y2="32"/>'
                '<line x1="40" y1="44" x2="76" y2="44"/></g>'
                '<circle cx="58" cy="14" r="3" fill="#3a4450"/>'
                '<rect x="92" y="32" width="8" height="12" fill="#3a4450"/>'
                '<g><rect x="130" y="28" width="16" height="16" rx="2" fill="#1f4e79"/>'
                '<rect x="148" y="28" width="16" height="16" rx="2" fill="#b00020"/>'
                '<rect x="139" y="22" width="16" height="16" rx="2" fill="#2e7d32"/></g>'
                '<g><rect x="200" y="38" width="90" height="6" fill="#7a5a33"/>'
                '<rect x="206" y="44" width="5" height="10" fill="#5a4020"/>'
                '<rect x="279" y="44" width="5" height="10" fill="#5a4020"/>'
                '<rect x="212" y="32" width="14" height="6" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="232" y="32" width="14" height="6" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="252" y="32" width="14" height="6" fill="#ffffff" stroke="#9aa5ad"/>'
                '<circle cx="219" cy="28" r="3.4" fill="#e8b98a"/><circle cx="239" cy="28" r="3.4" fill="#c98d64"/>'
                '<circle cx="259" cy="28" r="3.4" fill="#e8b98a"/></g>'
                '<path d="M300 44 L320 30 L340 44 Z" fill="#8a7a5c"/>')
    if n == 10:  # Gaza — clinic with cross, ambulance, rubble
        return ('<rect width="340" height="62" fill="#e8ddd0"/>'
                '<rect y="46" width="340" height="16" fill="#c9bda8"/>'
                '<rect x="30" y="18" width="110" height="30" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="30" y="18" width="110" height="7" fill="#b00020"/>'
                '<rect x="76" y="30" width="18" height="18" fill="#b00020"/>'
                '<rect x="83" y="33" width="4" height="12" fill="#fff"/>'
                '<rect x="79" y="37" width="12" height="4" fill="#fff"/>'
                '<rect x="40" y="32" width="12" height="12" fill="#7d8ea0"/>'
                '<rect x="116" y="32" width="12" height="12" fill="#7d8ea0"/>'
                '<g><rect x="180" y="32" width="52" height="16" rx="3" fill="#ffffff" stroke="#9aa5ad"/>'
                '<rect x="184" y="36" width="10" height="3" fill="#b00020"/><rect x="187" y="33" width="3" height="9" fill="#b00020"/>'
                '<circle cx="192" cy="50" r="3.4" fill="#1f2a33"/><circle cx="220" cy="50" r="3.4" fill="#1f2a33"/></g>'
                '<g fill="#8a8a8a"><rect x="256" y="40" width="20" height="8"/><rect x="280" y="44" width="16" height="6"/>'
                '<rect x="300" y="38" width="22" height="10" transform="rotate(-6 310 43)"/></g>'
                '<g fill="#5d7a3a"><circle cx="330" cy="30" r="7"/><rect x="328" y="36" width="3" height="12" fill="#5a4020"/></g>')
    if n == 11:  # Davis Cup — indoor hard court, net, two players, ball
        return ('<rect width="340" height="62" fill="#dce8f0"/>'
                '<rect width="340" height="14" fill="#2e5d8a"/>'
                '<g><circle cx="24" cy="8" r="2.8" fill="#e8b98a"/><circle cx="48" cy="8" r="2.8" fill="#c98d64"/><circle cx="72" cy="8" r="2.8" fill="#e8b98a"/><circle cx="96" cy="8" r="2.8" fill="#8a6a4a"/><circle cx="120" cy="8" r="2.8" fill="#e8b98a"/><circle cx="144" cy="8" r="2.8" fill="#c98d64"/><circle cx="168" cy="8" r="2.8" fill="#e8b98a"/><circle cx="192" cy="8" r="2.8" fill="#8a6a4a"/><circle cx="216" cy="8" r="2.8" fill="#e8b98a"/><circle cx="240" cy="8" r="2.8" fill="#c98d64"/><circle cx="264" cy="8" r="2.8" fill="#e8b98a"/><circle cx="288" cy="8" r="2.8" fill="#8a6a4a"/><circle cx="312" cy="8" r="2.8" fill="#e8b98a"/></g>'
                '<rect y="14" width="340" height="48" fill="#3a7d5c"/>'
                '<rect x="16" y="20" width="308" height="36" fill="#2f6db3"/>'
                '<rect x="16" y="20" width="308" height="36" fill="none" stroke="#ffffff" stroke-width="1.2"/>'
                '<line x1="120" y1="20" x2="120" y2="56" stroke="#ffffff" stroke-width="1"/>'
                '<line x1="220" y1="20" x2="220" y2="56" stroke="#ffffff" stroke-width="1"/>'
                '<line x1="120" y1="38" x2="220" y2="38" stroke="#ffffff" stroke-width="1"/>'
                '<rect x="166" y="20" width="8" height="4" fill="#1f2a33"/>'
                '<rect x="166" y="24" width="8" height="32" fill="#ffffff" opacity="0.8"/>'
                '<g><circle cx="62" cy="34" r="4" fill="#e8b98a"/><path d="M54 56 L56 42 L68 42 L70 56 Z" fill="#1f4e79"/><ellipse cx="76" cy="36" rx="7" ry="5" fill="none" stroke="#5a4020" stroke-width="1.6"/><line x1="70" y1="40" x2="76" y2="38" stroke="#5a4020" stroke-width="1.6"/></g>'
                '<g><circle cx="278" cy="34" r="4" fill="#c98d64"/><path d="M270 56 L272 42 L284 42 L286 56 Z" fill="#b00020"/><ellipse cx="264" cy="36" rx="7" ry="5" fill="none" stroke="#5a4020" stroke-width="1.6"/><line x1="270" y1="40" x2="264" y2="38" stroke="#5a4020" stroke-width="1.6"/></g>'
                '<circle cx="245" cy="16" r="3.5" fill="#f2c200"/>')
    raise ValueError("no illustration %r" % n)

# ---------------------------------------------------------------- html ----
BADGE_STYLE = {
    "OFFICIAL": "color:#1f4e79;border-color:#1f4e79;",
    "CONFIRMED": "color:#2e7d32;border-color:#2e7d32;",
    "REPORTED": "color:#b8860b;border-color:#b8860b;",
    "CLAIM": "color:#b00020;border-color:#b00020;",
}


def card_html(c):
    num, kicker, badge, tag, head, deck, why, region, lat, lon = c
    wide = num <= 3
    return (
        '<article class="card%s">'
        '<div class="ill"><svg viewBox="0 0 340 62" width="100%%" height="100%%" '
        'preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" '
        'aria-hidden="true">%s</svg>'
        '<span class="num">%d</span><span class="tag">%s</span></div>'
        '<div class="cbody"><div class="kick"><span>%s</span>'
        '<span class="badge" style="%s">%s</span></div>'
        '<h3>%s</h3><p class="deck">%s</p>'
        '<p class="why"><b>WHY IT MATTERS</b> %s</p></div></article>'
        % (" wide" if wide else "", ill(num), num, tag, kicker,
           BADGE_STYLE[badge], badge, head, deck, why))


def build_html():
    # ---- hard recounts: legend, chips, masthead must match the tags ----
    recount = Counter(S.REGION_TAGS)
    assert len(S.REGION_TAGS) == S.TOTAL_STORIES == 47, "tag count"
    assert len(S.CARDS) == 11 and len(S.ALSO) == 36, "card/also count"
    assert len(S.FIELDS) == 15, "field count"
    name_map = {"Europe": "EUROPE", "North America": "N. AMERICA",
                "Middle East": "MID. EAST", "East & SE Asia": "E & SE ASIA",
                "Latin America": "LAT. AM.", "Global": "GLOBAL",
                "South Asia": "S. ASIA", "Sub-Saharan Africa": "SUB-SAH.",
                "Oceania": "OCEANIA", "North Africa": "N. AFR"}
    for name, count, _ in S.REGIONS:
        long = [k for k, v in name_map.items() if v == name][0]
        assert recount[long] == count, "region mismatch %s" % name

    map_markup, ndots = map_svg()
    chips = "".join(
        '<span class="chip" style="background:%s">%s %d</span>'
        % (colour, name, count) for name, count, colour in S.REGIONS)
    kpis = "".join(
        '<div class="kpi"><div class="fig">%s</div><div class="lab">%s</div></div>'
        % (fig, lab) for fig, lab in S.KPIS)
    timeline = "".join(
        '<div class="tl"><b>%s</b> %s</div>' % (t, x) for t, x in S.TIMELINE)
    row1 = "".join(card_html(c) for c in S.CARDS[0:3])
    row2 = "".join(card_html(c) for c in S.CARDS[3:7])
    row3 = "".join(card_html(c) for c in S.CARDS[7:11])
    also_cols = []
    for half in (S.ALSO[0:18], S.ALSO[18:36]):
        also_cols.append("".join(
            '<div class="arow"><span class="ano">%d</span><span>%s</span></div>'
            % (n, t) for n, t, _, _, _ in half))
    legend = "".join(
        '<span class="leg"><i style="background:%s"></i>%s (%d)</span>'
        % (colour, name, count) for name, count, colour in S.REGIONS)

    html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>The World in One Day — Sunday 29 November 2026</title>
<!-- Composition pattern: broadsheet front page (the winning 26 Nov format, layout only):
     folio bar + date title + standfirst + KPI strip + region chips + UTC timeline,
     11 numbered picture cards (3 + 4 + 4), dotted world map + 36-more list,
     HOW SURE legend, DATE CHECK strip, footer. All text, stories and numbers are
     29 Nov 2026 from the research file + verified post-cut-off results — nothing copied from the 26 Nov image.
     Visual job: MAP + PROVE the day — every story dated, every claim badged.
     Topology: grid of cards over a map + ranked list. Takeaway: a Sunday of verdicts
     — Spain's right wins, Hormuz burns, Zelensky offers a ceasefire. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,400;1,9..144,600&family=Libre+Franklin:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fbf8f1}
body{width:1024px;font-family:'Libre Franklin',sans-serif;color:#141414}
.canvas{width:1024px;height:1024px;overflow:hidden;padding:12px 30px 8px;
  background:#fbf8f1;display:flex;flex-direction:column}
.folio{display:flex;justify-content:space-between;align-items:baseline;
  font-size:11px;font-weight:700;letter-spacing:.14em;color:#5a5a5a;
  border-bottom:1px solid #141414;padding-bottom:3px}
.folio b{color:#141414}
h1{font-family:'Fraunces',serif;font-weight:900;font-size:46px;line-height:1.02;
  letter-spacing:-.01em;margin-top:5px}
.standfirst{font-family:'Fraunces',serif;font-style:italic;font-weight:600;
  font-size:17px;line-height:1.25;color:#9e1b32;margin-top:2px;white-space:nowrap}
.kpis{display:flex;gap:6px;margin-top:6px}
.kpi{flex:1;border-top:2px solid #0b2a4a;padding-top:4px;text-align:center}
.kpi .fig{font-size:19px;font-weight:800;color:#0b2a4a;line-height:1.05}
.kpi .lab{font-size:9px;line-height:1.2;color:#5a5a5a;margin-top:1px}
.chips{display:flex;justify-content:center;gap:8px;margin-top:4px}
.chip{color:#fff;font-size:9.5px;font-weight:700;letter-spacing:.04em;
  padding:3px 8px;border-radius:2px;white-space:nowrap}
.timeline{display:flex;align-items:center;background:#0b2a4a;color:#fff;
  margin-top:4px;height:24px;padding:0 10px;gap:0}
.timeline .tlabel{font-size:9px;font-weight:800;letter-spacing:.1em;color:#f2c200;
  white-space:nowrap;margin-right:12px}
.tl{flex:1;text-align:center;font-size:9px;white-space:nowrap;
  border-left:1px solid rgba(255,255,255,.35);padding:0 4px}
.tl b{color:#f2c200;font-weight:800}
.cards{margin-top:5px;display:flex;flex-direction:column;gap:5px}
.crow{display:flex;gap:8px}
.card{flex:1;background:#fff;border:1px solid #c8bc9f;display:flex;flex-direction:column;overflow:hidden}
.row1 .card{height:152px}.row2 .card,.row3 .card{height:146px}
.ill{position:relative;height:40px;flex:none}
.ill svg{display:block}
.num{position:absolute;left:5px;top:5px;width:20px;height:20px;border-radius:50%;
  background:#b00020;color:#fff;font-size:11px;font-weight:800;line-height:20px;text-align:center}
.tag{position:absolute;right:5px;top:5px;background:rgba(11,42,74,.88);color:#fff;
  font-size:9px;font-weight:800;letter-spacing:.05em;padding:2px 5px;border-radius:2px}
.cbody{padding:5px 7px 6px;display:flex;flex-direction:column;flex:1}
.kick{display:flex;justify-content:space-between;align-items:baseline;gap:4px}
.kick span:first-child{font-size:9px;font-weight:800;letter-spacing:.04em;color:#b00020}
.badge{font-size:9px;font-weight:800;letter-spacing:.05em;border:1px solid;
  padding:1px 3px;border-radius:2px;white-space:nowrap}
.card h3{font-size:12.5px;font-weight:800;line-height:1.15;margin-top:3px}
.card.wide h3{font-size:13.5px}
.deck{font-size:9.5px;line-height:1.25;color:#444;margin-top:3px}
.why{font-size:9px;line-height:1.3;color:#444;margin-top:auto;padding-top:3px}
.why b{color:#b00020}
.bottom{display:flex;gap:20px;margin-top:4px}
.mapcol{width:330px;flex:none}
.alsocol{flex:1}
.sect{font-size:11px;font-weight:800;letter-spacing:.08em;color:#0b2a4a}
.sect small{font-size:9px;font-weight:600;letter-spacing:.02em;color:#5a5a5a}
.mapbox{height:185px;margin-top:4px}
.legend{display:flex;flex-wrap:wrap;gap:3px 10px;margin-top:2px}
.leg{font-size:9px;color:#444;white-space:nowrap}
.leg i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:3px}
.alsolist{display:flex;gap:24px;margin-top:4px}
.acol{flex:1}
.arow{display:flex;gap:5px;font-size:9px;line-height:14px;color:#222}
.ano{font-weight:800;color:#b00020;flex:none}
.howsure{font-size:9px;color:#444;margin-top:2px}
.datecheck{background:#fff0f0;border:1.5px solid #b00020;padding:3px 10px;
  font-size:9px;line-height:1.35;color:#222;margin-top:4px}
.datecheck b{color:#b00020}
.footer{margin-top:2px;text-align:center;font-size:9px;line-height:1.4;color:#5a5a5a}
</style></head>
<body><div class="canvas">
<div class="folio"><span><b>__LEFT__</b></span><span>__RIGHT__</span></div>
<h1 data-hero>__TITLE__</h1>
<div class="standfirst">__STAND__</div>
<div class="kpis">__KPIS__</div>
<div class="chips">__CHIPS__</div>
<div class="timeline"><span class="tlabel">THE DAY IN UTC</span>__TL__</div>
<div class="cards">
<div class="crow row1">__ROW1__</div>
<div class="crow row2">__ROW2__</div>
<div class="crow row3">__ROW3__</div>
</div>
<div class="bottom">
<div class="mapcol"><div class="sect">WHERE IT HAPPENED <small>numbers match pictures 1&ndash;11</small></div>
<div class="mapbox">__MAP__</div><div class="legend">__LEGEND__</div></div>
<div class="alsocol"><div class="sect">ALSO ON SUNDAY 29 NOVEMBER &mdash; 36 MORE DATED STORIES</div>
<div class="alsolist"><div class="acol">__ALSO_A__</div><div class="acol">__ALSO_B__</div></div></div>
</div>
<div class="howsure">__HOWSURE__</div>
<div class="datecheck"><b>DATE CHECK</b> &mdash; __DATECHECK__</div>
<div class="footer">__FOOT1__<br>__FOOT2__</div>
</div></body></html>"""
    html = (html.replace("__LEFT__", S.MASTHEAD_LEFT)
            .replace("__RIGHT__", S.MASTHEAD_RIGHT)
            .replace("__TITLE__", S.TITLE)
            .replace("__STAND__", S.STANDFIRST)
            .replace("__KPIS__", kpis)
            .replace("__CHIPS__", chips)
            .replace("__TL__", timeline)
            .replace("__ROW1__", row1)
            .replace("__ROW2__", row2)
            .replace("__ROW3__", row3)
            .replace("__MAP__", map_markup)
            .replace("__LEGEND__", legend)
            .replace("__ALSO_A__", also_cols[0])
            .replace("__ALSO_B__", also_cols[1])
            .replace("__HOWSURE__", S.HOW_SURE)
            .replace("__DATECHECK__", S.DATE_CHECK.split("—", 1)[1].strip())
            .replace("__FOOT1__", S.FOOTER_1)
            .replace("__FOOT2__", S.FOOTER_2))
    return html, ndots


def main():
    html, ndots = build_html()
    out = os.path.join(HERE, "world-in-one-day-20261129.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote %s (%d bytes, %d map dots)" % (out, len(html), ndots))


if __name__ == "__main__":
    main()
