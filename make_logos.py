"""Draw the PNG versions of the logo, to match ``static/logos/logo.svg``.

uv run --with pillow python make_logos.py
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw

# The grid of the SVG.
GRID = 64
# Drawn this many times too large and scaled down, to smooth the edges.
OVERSAMPLE = 8
SIZES = (32, 64, 180, 512)
TILE = (27, 31, 35)
# Name and color of each version on a transparent ground.
COLORS = {
    "black": (25, 25, 25),
    "green": (16, 142, 62),
    "green-bright": (28, 184, 88),
    "white": (244, 245, 246),
}

_BARS = ((21.5, 34.0), (29.25, 28.0), (37.0, 22.0))
_BAR_WIDTH = 5.5
_BASELINE = 42.0
_CENTER = 32.0
# The hollow circle at the head of the ring: the middle of its line.
_DOT = 5.5
_DOT_STROKE = 3.0
_RADIUS = 22.0
_STROKE = 5.0
# Where the ring starts, joined to the line of the circle, and where it ends, in degrees
# clockwise from the top.
_START = 16.99
_SWEEP = 289.93


def mask(size: int, inset: float = 0.0) -> Image.Image:
    """The mark as a mask of ``size`` pixels, shrunk toward the middle by ``inset``."""
    large = size * OVERSAMPLE
    scale = large / GRID * (1 - 2 * inset)
    shift = large * inset

    def at(value: float) -> float:
        return value * scale + shift

    image = Image.new("L", (large, large), 0)
    draw = ImageDraw.Draw(image)
    outer = _RADIUS + _STROKE / 2
    draw.arc(
        [at(_CENTER - outer), at(_CENTER - outer), at(_CENTER + outer), at(_CENTER + outer)],
        start=270 + _START,
        end=270 + _SWEEP,
        fill=255,
        width=round(_STROKE * scale),
    )
    # The round ends of the ring.
    for degrees in (_START, _SWEEP):
        angle = math.radians(degrees)
        x, y = _CENTER + _RADIUS * math.sin(angle), _CENTER - _RADIUS * math.cos(angle)
        radius = _STROKE / 2
        draw.ellipse([at(x - radius), at(y - radius), at(x + radius), at(y + radius)], fill=255)
    outer = _DOT + _DOT_STROKE / 2
    top = _CENTER - _RADIUS
    draw.ellipse(
        [at(_CENTER - outer), at(top - outer), at(_CENTER + outer), at(top + outer)],
        outline=255,
        width=round(_DOT_STROKE * scale),
    )
    for left, top in _BARS:
        draw.rounded_rectangle(
            [at(left), at(top), at(left + _BAR_WIDTH), at(_BASELINE)],
            fill=255,
            radius=1.75 * scale,
        )
    return image.resize((size, size), Image.Resampling.LANCZOS)


def main() -> None:
    """Write every version at every size."""
    target = Path(__file__).parent / "static" / "logos" / "png"
    target.mkdir(exist_ok=True)
    for size in SIZES:
        for name, color in COLORS.items():
            image = Image.new("RGBA", (size, size), (*color, 0))
            image.putalpha(mask(size))
            image.save(target / f"logo-{name}-{size}.png", optimize=True)
        # For an app icon or a social picture: the mark on the dark ground of
        # the cards, with rounded corners.
        corners = Image.new("L", (size * OVERSAMPLE, size * OVERSAMPLE), 0)
        ImageDraw.Draw(corners).rounded_rectangle(
            [0, 0, size * OVERSAMPLE - 1, size * OVERSAMPLE - 1],
            fill=255,
            radius=size * OVERSAMPLE * 14 // GRID,
        )
        tile = Image.new("RGBA", (size, size), (*TILE, 255))
        tile.paste(
            Image.new("RGBA", (size, size), (*COLORS["green-bright"], 255)), mask=mask(size, 0.14)
        )
        tile.putalpha(corners.resize((size, size), Image.Resampling.LANCZOS))
        tile.save(target / f"logo-tile-{size}.png", optimize=True)
    print(f"wrote: {len(SIZES) * (len(COLORS) + 1)} files in static/logos/png")


if __name__ == "__main__":
    main()
