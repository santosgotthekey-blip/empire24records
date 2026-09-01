from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
SITE_ORIGIN = "https://www.empire24records.com"


class AssetParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []
        self.anchors: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {name: value for name, value in attrs if value}
        for attr in ("src", "href"):
            if attr in attr_map:
                self.refs.append(attr_map[attr])

        if tag == "a" and attr_map.get("href"):
            self.anchors.append(attr_map["href"])

        if attr_map.get("id"):
            self.ids.add(attr_map["id"])

        content = attr_map.get("content")
        if content and content.startswith(SITE_ORIGIN):
            self.refs.append(content)


def local_path_for_ref(html_file: Path, ref: str) -> Path | None:
    parsed = urlparse(ref)
    if parsed.scheme and parsed.netloc:
        if f"{parsed.scheme}://{parsed.netloc}" != SITE_ORIGIN:
            return None
        path = parsed.path.lstrip("/")
        return ROOT / unquote(path)

    if ref.startswith(("mailto:", "tel:", "#", "http://", "https://")):
        return None

    path = ref.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    return (html_file.parent / unquote(path)).resolve()


def check_html_assets() -> list[str]:
    missing: list[str] = []
    for html_file in ROOT.rglob("*.html"):
        if ".git" in html_file.parts:
            continue
        parser = AssetParser()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for ref in parser.refs:
            path = local_path_for_ref(html_file, ref)
            if path and not path.exists():
                missing.append(f"{html_file.relative_to(ROOT)} -> {ref}")
    return missing


def check_page_anchors() -> list[str]:
    missing: list[str] = []
    for html_file in ROOT.rglob("*.html"):
        if ".git" in html_file.parts:
            continue

        parser = AssetParser()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for href in parser.anchors:
            parsed = urlparse(href)
            if parsed.scheme or parsed.netloc or not parsed.fragment:
                continue

            path_part = unquote(parsed.path)
            target_file = (html_file.parent / path_part).resolve() if path_part else html_file
            if target_file.is_dir():
                target_file = target_file / "index.html"
            if not target_file.exists():
                continue

            target_parser = AssetParser()
            target_parser.feed(target_file.read_text(encoding="utf-8"))
            if parsed.fragment not in target_parser.ids:
                missing.append(f"{html_file.relative_to(ROOT)} -> {href}")
    return missing


def check_manifests() -> list[str]:
    missing: list[str] = []
    for manifest in ROOT.rglob("*.webmanifest"):
        data = json.loads(manifest.read_text(encoding="utf-8"))
        for icon in data.get("icons", []):
            src = icon.get("src")
            if not src:
                continue
            path = (manifest.parent / src).resolve()
            if not path.exists():
                missing.append(f"{manifest.relative_to(ROOT)} -> {src}")
    return missing


def main() -> None:
    missing = check_html_assets() + check_manifests() + check_page_anchors()
    if missing:
        print("Missing local assets:")
        for item in missing:
            print(f"- {item}")
        raise SystemExit(1)

    print("All local asset references exist.")


if __name__ == "__main__":
    main()
