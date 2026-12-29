#!/usr/bin/env python3
"""Build a low-cost preview animatic MP4 from static keyframe images + voiceover WAV.

Requires FFmpeg on PATH. Use this BEFORE spending AI video generation credits!

Expected CSV manifest (UTF-8):
    image,duration
    frames/shot_01.png,6.0
    frames/shot_02.png,8.5
"""
import argparse
import csv
import pathlib
import shutil
import subprocess
import sys
import tempfile


def main() -> int:
    parser = argparse.ArgumentParser(description="Build preview animatic before AI video renders")
    parser.add_argument("--manifest", required=True, help="CSV with columns: image,duration")
    parser.add_argument("--audio", required=True, help="Path to voiceover WAV/MP3 file")
    parser.add_argument("--output", default="animatic_preview.mp4", help="Output MP4 path")
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--size", default="1920x1080")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("FFmpeg not found on PATH. Install via: winget install --id Gyan.FFmpeg -e", file=sys.stderr)
        return 1

    manifest_path = pathlib.Path(args.manifest).resolve()
    audio_path = pathlib.Path(args.audio).resolve()
    output_path = pathlib.Path(args.output).resolve()
    base_dir = manifest_path.parent
    width, height = args.size.lower().split("x")

    rows = []
    with manifest_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            img = (base_dir / row["image"]).resolve()
            dur = float(row["duration"])
            if not img.exists():
                print(f"Missing image: {img}", file=sys.stderr)
                return 1
            rows.append((img, dur))

    if not rows:
        print("Manifest has no shots.", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        clips = []
        for idx, (img, dur) in enumerate(rows, start=1):
            frames = max(1, int(round(dur * args.fps)))
            clip = tmp_dir / f"shot_{idx:03d}.mp4"
            # Gentle Ken Burns slow zoom-in to test pacing visually at $0 AI video cost
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},"
                f"zoompan=z='min(zoom+0.0005,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                f":d={frames}:s={width}x{height}:fps={args.fps},"
                f"format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y", "-i", str(img), "-vf", vf,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-an", str(clip),
            ]
            subprocess.run(cmd, check=True)
            clips.append(clip)

        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text(
            "\n".join(f"file '{c.as_posix()}'" for c in clips), encoding="utf-8"
        )
        cmd_final = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-i", str(audio_path), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-shortest", str(output_path),
        ]
        subprocess.run(cmd_final, check=True)

    print(f"Preview animatic created: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
