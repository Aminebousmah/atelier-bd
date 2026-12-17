"""Draw the app icons (yellow square, comic speech bubble, red pencil) into app/icons/."""
import os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app", "icons")
os.makedirs(OUT, exist_ok=True)
INK, YEL, RED, PAPER, WOOD = "#16161b", "#ffcc2e", "#e5383b", "#ffffff", "#f3d9b1"

for size in (512, 192, 180):
    s = 4 * size  # draw large, then downscale for smooth edges
    u = s / 100
    im = Image.new("RGB", (s, s), YEL)
    d = ImageDraw.Draw(im)
    # halftone dots
    for y in range(0, s, int(6 * u)):
        for x in range(0, s, int(6 * u)):
            d.ellipse((x - .9 * u, y - .9 * u, x + .9 * u, y + .9 * u), fill="#f0b800")
    # speech bubble (kept inside the maskable safe zone)
    w = int(3.2 * u)
    d.rounded_rectangle((20 * u, 22 * u, 80 * u, 64 * u), radius=12 * u, fill=PAPER, outline=INK, width=w)
    d.polygon([(34 * u, 61 * u), (30 * u, 78 * u), (48 * u, 62 * u)], fill=PAPER)
    d.line([(34 * u, 63.5 * u), (30 * u, 78 * u), (48 * u, 63.5 * u)], fill=INK, width=w, joint="curve")
    # pencil across the bubble
    import math
    a = math.radians(-35)
    def rot(px, py, cx=50 * u, cy=43 * u):
        return (cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a))
    body = [rot(-22 * u, -5 * u), rot(12 * u, -5 * u), rot(12 * u, 5 * u), rot(-22 * u, 5 * u)]
    tip = [rot(12 * u, -5 * u), rot(24 * u, 0), rot(12 * u, 5 * u)]
    lead = [rot(20 * u, -1.7 * u), rot(24 * u, 0), rot(20 * u, 1.7 * u)]
    d.polygon(body, fill=RED, outline=INK, width=w)
    d.polygon(tip, fill=WOOD, outline=INK, width=w)
    d.polygon(lead, fill=INK)
    im.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, f"icon-{size}.png"))
print("icons written to", OUT)
