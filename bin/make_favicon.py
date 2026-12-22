"""Neural-network favicon: white 2-3-1 network on the site blue (#1f5fa8).

Usage: python bin/make_favicon.py <out_dir>, then copy favicon.svg and
apple-touch-icon.png to assets/img/ and favicon.ico to the repo root.
"""
import sys
from PIL import Image, ImageDraw

out_dir = sys.argv[1]
BLUE, WHITE = "#1f5fa8", "#ffffff"
layers = [[(16, 21), (16, 43)], [(32, 13), (32, 32), (32, 51)], [(48, 32)]]
edges = [(a, b) for i in range(len(layers) - 1) for a in layers[i] for b in layers[i + 1]]
nodes = [n for layer in layers for n in layer]
R, W, RAD = 5.2, 2.6, 14  # node radius, edge width, corner radius (64-unit grid)

svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">',
    f'<rect width="64" height="64" rx="{RAD}" fill="{BLUE}"/>',
    f'<g stroke="{WHITE}" stroke-opacity="0.75" stroke-width="{W}" stroke-linecap="round">',
    *[f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in edges],
    "</g>",
    f'<g fill="{WHITE}">',
    *[f'<circle cx="{x}" cy="{y}" r="{R}"/>' for x, y in nodes],
    "</g>",
    "</svg>",
]
open(f"{out_dir}/favicon.svg", "w", encoding="utf-8").write("\n".join(svg) + "\n")


def render(size, rounded=True):
    s = 16  # supersample
    k = size * s / 64
    im = Image.new("RGBA", (size * s, size * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if rounded:
        d.rounded_rectangle([0, 0, size * s - 1, size * s - 1], radius=RAD * k, fill=BLUE)
    else:
        d.rectangle([0, 0, size * s, size * s], fill=BLUE)
    edge = Image.new("RGBA", im.size, (0, 0, 0, 0))
    de = ImageDraw.Draw(edge)
    for a, b in edges:
        de.line([a[0] * k, a[1] * k, b[0] * k, b[1] * k], fill=(255, 255, 255, 191), width=round(W * k))
    im = Image.alpha_composite(im, edge)
    d = ImageDraw.Draw(im)
    for x, y in nodes:
        d.ellipse([(x - R) * k, (y - R) * k, (x + R) * k, (y + R) * k], fill=WHITE)
    return im.resize((size, size), Image.LANCZOS)


# iOS draws its own rounded mask, so the touch icon is a full square.
render(180, rounded=False).convert("RGB").save(f"{out_dir}/apple-touch-icon.png", optimize=True)
render(48).save(f"{out_dir}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
render(256).save(f"{out_dir}/preview-256.png")
