#!/usr/bin/env python3
"""Scaffold a new episode production folder from templates."""
import argparse
import pathlib
import re
import sys


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\-]+", "-", text)
    return re.sub(r"-+", "-", text).strip("-")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new studio episode folder")
    parser.add_argument("episode_id", help="e.g. ep02")
    parser.add_argument("slug", help="ASCII slug, e.g. con-on-ma")
    parser.add_argument("--title", default="", help="Vietnamese episode title")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    folder_name = f"{slugify(args.episode_id)}-{slugify(args.slug)}"
    ep_dir = root / "episodes" / folder_name
    if ep_dir.exists():
        print(f"Folder already exists: {ep_dir}", file=sys.stderr)
        return 1

    ep_dir.mkdir(parents=True)
    brief_tpl = (root / "templates" / "episode-brief-template.md").read_text(encoding="utf-8")
    va_tpl = (root / "templates" / "voice-actor-brief-template.md").read_text(encoding="utf-8")

    title = args.title or args.slug
    (ep_dir / "00-brief.md").write_text(
        brief_tpl.replace("[MÃ TẬP]", args.episode_id.upper()).replace("[TÊN TẬP]", title),
        encoding="utf-8",
    )
    (ep_dir / "01-script-vi-en.md").write_text(
        f"# Kịch bản {args.episode_id.upper()} — {title}\n\n## Bản Tiếng Việt\n\n## English Transcreation\n\n## Shorts Cutdowns (9:16)\n",
        encoding="utf-8",
    )
    (ep_dir / "02-storyboard-prompts.md").write_text(
        f"# Storyboard & Prompts — {args.episode_id.upper()}\n\n> Dùng Style Tail trong `bible/world-and-style-bible.md`. KHÔNG ghi từ khóa thương hiệu bên thứ 3.\n",
        encoding="utf-8",
    )
    (ep_dir / "03-voice-actor-sheet.md").write_text(
        va_tpl.replace("[MÃ TẬP]", args.episode_id.upper()),
        encoding="utf-8",
    )
    (ep_dir / "04-publish-pack.md").write_text(
        f"# Publish Pack — {args.episode_id.upper()} ({title})\n\n## Tiêu đề (VI / EN)\n\n## Thumbnail Ideas\n\n## Description & Chapters\n\n## Pinned Comment\n",
        encoding="utf-8",
    )

    print(f"Created episode pack: {ep_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
