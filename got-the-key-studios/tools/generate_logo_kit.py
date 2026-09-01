from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageOps


BRAND = "got-the-key-studios"
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def logo_alpha(source: Image.Image) -> Image.Image:
    gray = ImageOps.grayscale(source)

    def normalize(value: int) -> int:
        if value < 22:
            return 0
        if value > 246:
            return 255
        return int((value - 22) * 255 / (246 - 22))

    return gray.point(normalize)


def crop_to_alpha(image: Image.Image, padding_ratio: float = 0.04) -> Image.Image:
    bbox = image.getchannel("A").getbbox()
    if not bbox:
        return image
    left, top, right, bottom = bbox
    width = right - left
    height = bottom - top
    pad = int(max(width, height) * padding_ratio)
    left = max(0, left - pad)
    top = max(0, top - pad)
    right = min(image.width, right + pad)
    bottom = min(image.height, bottom + pad)
    return image.crop((left, top, right, bottom))


def build_transparent_logo(source: Image.Image, fill: tuple[int, int, int]) -> Image.Image:
    alpha = logo_alpha(source)
    rgba = Image.new("RGBA", source.size, fill + (0,))
    rgba.putalpha(alpha)
    return crop_to_alpha(rgba)


def fit_logo(
    logo: Image.Image,
    canvas_size: tuple[int, int],
    padding: float = 0.12,
    background: tuple[int, int, int] | None = BLACK,
    safe_box: tuple[int, int] | None = None,
) -> Image.Image:
    canvas_w, canvas_h = canvas_size
    target_w, target_h = safe_box or canvas_size
    max_w = int(target_w * (1 - padding * 2))
    max_h = int(target_h * (1 - padding * 2))
    scale = min(max_w / logo.width, max_h / logo.height)
    resized = logo.resize(
        (max(1, int(logo.width * scale)), max(1, int(logo.height * scale))),
        Image.Resampling.LANCZOS,
    )

    if background is None:
        canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
    else:
        canvas = Image.new("RGBA", canvas_size, background + (255,))

    x = (canvas_w - resized.width) // 2
    y = (canvas_h - resized.height) // 2
    canvas.alpha_composite(resized, (x, y))
    return canvas


def save_canvas(
    logo: Image.Image,
    output: Path,
    size: tuple[int, int],
    padding: float = 0.12,
    background: tuple[int, int, int] | None = BLACK,
    safe_box: tuple[int, int] | None = None,
    quality: int = 92,
) -> None:
    ensure_dir(output.parent)
    image = fit_logo(logo, size, padding=padding, background=background, safe_box=safe_box)
    if output.suffix.lower() in {".jpg", ".jpeg"}:
        image.convert("RGB").save(output, quality=quality, optimize=True, progressive=True)
    else:
        image.save(output, optimize=True)


def save_scaled_transparent(logo: Image.Image, output: Path, width: int) -> None:
    ensure_dir(output.parent)
    height = max(1, int(width * logo.height / logo.width))
    logo.resize((width, height), Image.Resampling.LANCZOS).save(output, optimize=True)


def save_icon(icon_logo: Image.Image, output: Path, size: int, background: tuple[int, int, int] = BLACK) -> None:
    save_canvas(icon_logo, output, (size, size), padding=0.16, background=background)


def save_ico(icon_logo: Image.Image, output: Path) -> None:
    ensure_dir(output.parent)
    sizes = [(16, 16), (32, 32), (48, 48)]
    frames = [
        fit_logo(icon_logo, size, padding=0.16, background=BLACK).convert("RGBA")
        for size in sizes
    ]
    frames[0].save(output, sizes=sizes, append_images=frames[1:])


def build_icon_logo(wordmark: Image.Image) -> Image.Image:
    # The source has intertwined glyphs and no standalone mark; use the full logo to avoid clipped shapes.
    return wordmark


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GOT THE KEY STUDIOS logo assets.")
    parser.add_argument("source", type=Path, help="Source logo image.")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("got-the-key-studios/assets/logo-kit"),
        help="Output directory.",
    )
    args = parser.parse_args()

    source_path = args.source
    output_root = args.out
    ensure_dir(output_root)

    source = Image.open(source_path).convert("RGB")
    wordmark_white = build_transparent_logo(source, WHITE)
    wordmark_black = build_transparent_logo(source, BLACK)
    icon_white = build_icon_logo(wordmark_white)

    master_dir = output_root / "master"
    website_dir = output_root / "website"
    social_dir = output_root / "social"
    favicon_dir = output_root / "favicon"

    ensure_dir(master_dir)
    shutil.copy2(source_path, master_dir / f"{BRAND}-original.jpg")
    wordmark_white.save(master_dir / f"{BRAND}-wordmark-white-transparent.png", optimize=True)
    wordmark_black.save(master_dir / f"{BRAND}-wordmark-black-transparent.png", optimize=True)
    fit_logo(wordmark_white, wordmark_white.size, padding=0, background=BLACK).save(
        master_dir / f"{BRAND}-wordmark-white-on-black.png",
        optimize=True,
    )
    icon_white.save(master_dir / f"{BRAND}-compact-mark-white-transparent.png", optimize=True)

    for width in (320, 640, 1024, 1600):
        save_scaled_transparent(
            wordmark_white,
            website_dir / f"{BRAND}-wordmark-transparent-{width}w.png",
            width,
        )

    website_specs = [
        ("hero-1920x1080.jpg", (1920, 1080), 0.12),
        ("header-1600x600.png", (1600, 600), 0.10),
        ("open-graph-1200x630.jpg", (1200, 630), 0.12),
        ("twitter-card-1200x675.jpg", (1200, 675), 0.12),
    ]
    for name, size, padding in website_specs:
        save_canvas(wordmark_white, website_dir / f"{BRAND}-{name}", size, padding=padding)

    social_specs = [
        ("instagram-feed-square-1080x1080.png", (1080, 1080), 0.12),
        ("instagram-feed-portrait-1080x1350.png", (1080, 1350), 0.13),
        ("instagram-story-reel-1080x1920.png", (1080, 1920), 0.13),
        ("tiktok-post-cover-1080x1920.png", (1080, 1920), 0.13),
        ("threads-feed-portrait-1080x1350.png", (1080, 1350), 0.13),
        ("facebook-feed-square-1080x1080.png", (1080, 1080), 0.12),
        ("facebook-story-1080x1920.png", (1080, 1920), 0.13),
        ("facebook-link-share-1200x630.jpg", (1200, 630), 0.12),
        ("linkedin-post-square-1080x1080.png", (1080, 1080), 0.12),
        ("linkedin-post-landscape-1200x627.jpg", (1200, 627), 0.12),
        ("x-twitter-post-1200x675.jpg", (1200, 675), 0.12),
        ("x-twitter-square-1080x1080.png", (1080, 1080), 0.12),
        ("youtube-thumbnail-1280x720.jpg", (1280, 720), 0.12),
        ("snapchat-story-1080x1920.jpg", (1080, 1920), 0.13),
        ("pinterest-standard-pin-1000x1500.png", (1000, 1500), 0.13),
        ("spotify-apple-music-profile-3000x3000.png", (3000, 3000), 0.15),
    ]
    for name, size, padding in social_specs:
        save_canvas(wordmark_white, social_dir / f"{BRAND}-{name}", size, padding=padding)

    cover_specs = [
        ("youtube-banner-2560x1440.png", (2560, 1440), (1546, 423), 0.08),
        ("x-twitter-header-1500x500.png", (1500, 500), None, 0.10),
        ("linkedin-company-cover-1128x191.png", (1128, 191), None, 0.09),
        ("facebook-page-cover-1640x924.png", (1640, 924), None, 0.11),
        ("soundcloud-banner-2480x520.png", (2480, 520), None, 0.09),
    ]
    for name, size, safe_box, padding in cover_specs:
        save_canvas(
            wordmark_white,
            social_dir / f"{BRAND}-{name}",
            size,
            padding=padding,
            safe_box=safe_box,
        )

    avatar_sizes = (320, 512, 800, 1080)
    for size in avatar_sizes:
        save_icon(wordmark_white, social_dir / f"{BRAND}-avatar-full-{size}x{size}.png", size)
        save_icon(icon_white, social_dir / f"{BRAND}-avatar-compact-{size}x{size}.png", size)

    for size in (16, 32, 48, 180, 192, 512):
        save_icon(icon_white, favicon_dir / f"{BRAND}-icon-{size}x{size}.png", size)
    save_ico(icon_white, favicon_dir / "favicon.ico")
    shutil.copy2(favicon_dir / f"{BRAND}-icon-180x180.png", favicon_dir / "apple-touch-icon.png")

    manifest = {
        "name": "GOT THE KEY STUDIOS",
        "short_name": "GTK Studios",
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
        "theme_color": "#050505",
        "background_color": "#050505",
        "display": "standalone",
    }
    (output_root / "site.webmanifest").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    guide = """# GOT THE KEY STUDIOS Logo Kit

Kit generato dal master `master/got-the-key-studios-original.jpg`.

## Uso rapido

- Profilo Instagram/TikTok/Threads: usa `social/got-the-key-studios-avatar-full-1080x1080.png`.
- Favicon e icone app: usa i file in `favicon/`.
- Anteprima sito e link WhatsApp/social: usa `website/got-the-key-studios-open-graph-1200x630.jpg`.
- X/Twitter card: usa `website/got-the-key-studios-twitter-card-1200x675.jpg`.
- Header sito o sezione web: usa `website/got-the-key-studios-wordmark-transparent-1024w.png` o `website/got-the-key-studios-header-1600x600.png`.
- YouTube banner: usa `social/got-the-key-studios-youtube-banner-2560x1440.png`.
- SoundCloud banner: usa `social/got-the-key-studios-soundcloud-banner-2480x520.png`.

## Note

Il master non contiene un simbolo separato isolabile senza tagliare i glifi. Per questo anche le versioni favicon e avatar mantengono il logo intero dentro un canvas con margine.
"""
    (output_root / "README.md").write_text(guide, encoding="utf-8")


if __name__ == "__main__":
    main()
