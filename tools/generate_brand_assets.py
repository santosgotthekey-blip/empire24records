from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageOps


BRAND = "empire24-records"
BLACK = (0, 0, 0)


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def fit_logo(
    logo: Image.Image,
    canvas_size: tuple[int, int],
    padding: float = 0.14,
    background: tuple[int, int, int] = BLACK,
) -> Image.Image:
    canvas_w, canvas_h = canvas_size
    max_w = int(canvas_w * (1 - padding * 2))
    max_h = int(canvas_h * (1 - padding * 2))
    scale = min(max_w / logo.width, max_h / logo.height)
    resized = logo.resize(
        (max(1, int(logo.width * scale)), max(1, int(logo.height * scale))),
        Image.Resampling.LANCZOS,
    )
    canvas = Image.new("RGBA", canvas_size, background + (255,))
    x = (canvas_w - resized.width) // 2
    y = (canvas_h - resized.height) // 2
    canvas.alpha_composite(resized.convert("RGBA"), (x, y))
    return canvas


def logo_alpha(source: Image.Image) -> Image.Image:
    gray = ImageOps.grayscale(source.convert("RGB"))

    def normalize(value: int) -> int:
        if value < 20:
            return 0
        if value > 245:
            return 255
        return int((value - 20) * 255 / (245 - 20))

    return gray.point(normalize)


def build_transparent_logo(source: Image.Image) -> Image.Image:
    alpha = logo_alpha(source)
    rgba = Image.new("RGBA", source.size, (255, 255, 255, 0))
    rgba.putalpha(alpha)
    bbox = rgba.getchannel("A").getbbox()
    return rgba.crop(bbox) if bbox else rgba


def save_canvas(
    logo: Image.Image,
    output: Path,
    size: tuple[int, int],
    padding: float = 0.14,
    quality: int = 92,
) -> None:
    ensure_dir(output.parent)
    image = fit_logo(logo, size, padding=padding)
    if output.suffix.lower() in {".jpg", ".jpeg"}:
        image.convert("RGB").save(output, quality=quality, optimize=True, progressive=True)
    else:
        image.save(output, optimize=True)


def save_ico(logo: Image.Image, output: Path) -> None:
    ensure_dir(output.parent)
    sizes = [(16, 16), (32, 32), (48, 48)]
    frames = [fit_logo(logo, size, padding=0.08).convert("RGBA") for size in sizes]
    frames[0].save(output, sizes=sizes, append_images=frames[1:])


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Empire24 Records web brand assets.")
    parser.add_argument("source", type=Path, help="Source Empire24 logo image.")
    parser.add_argument("--out", type=Path, default=Path("assets/brand"), help="Output directory.")
    args = parser.parse_args()

    source_path = args.source
    output_root = args.out
    master_dir = output_root / "master"
    website_dir = output_root / "website"
    favicon_dir = output_root / "favicon"

    logo = build_transparent_logo(Image.open(source_path))
    ensure_dir(master_dir)
    shutil.copy2(source_path, master_dir / f"{BRAND}-original.png")

    save_canvas(logo, website_dir / f"{BRAND}-open-graph-1200x630.jpg", (1200, 630), padding=0.16)
    save_canvas(logo, website_dir / f"{BRAND}-twitter-card-1200x675.jpg", (1200, 675), padding=0.16)
    save_canvas(logo, website_dir / f"{BRAND}-hero-logo-1200x1200.png", (1200, 1200), padding=0.08)

    for size in (16, 32, 48, 180, 192, 512):
        save_canvas(logo, favicon_dir / f"{BRAND}-icon-{size}x{size}.png", (size, size), padding=0.08)
    save_ico(logo, favicon_dir / "favicon.ico")
    shutil.copy2(favicon_dir / f"{BRAND}-icon-180x180.png", favicon_dir / "apple-touch-icon.png")

    manifest = {
        "name": "Empire24 Records",
        "short_name": "Empire24",
        "icons": [
            {
                "src": f"favicon/{BRAND}-icon-192x192.png",
                "sizes": "192x192",
                "type": "image/png",
            },
            {
                "src": f"favicon/{BRAND}-icon-512x512.png",
                "sizes": "512x512",
                "type": "image/png",
            },
        ],
        "theme_color": "#000000",
        "background_color": "#000000",
        "display": "standalone",
    }
    (output_root / "site.webmanifest").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    guide = """# Empire24 Records Brand Assets

Kit generato dal master `master/empire24-records-original.png`.

## Uso rapido

- Anteprima social principale: `website/empire24-records-open-graph-1200x630.jpg`.
- X/Twitter card: `website/empire24-records-twitter-card-1200x675.jpg`.
- Logo quadrato per sezioni web: `website/empire24-records-hero-logo-1200x1200.png`.
- Favicon e icone app: usa i file in `favicon/`.
"""
    (output_root / "README.md").write_text(guide, encoding="utf-8")


if __name__ == "__main__":
    main()
