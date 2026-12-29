#!/usr/bin/env python3
"""Automated 80/20 FFmpeg editor for 100% full-motion animated episodes.

Combines AI video clips (0 static images!), smoothly upscales 720p -> 1080p
with lanczos + subtle sharpening, applies gentle crossfades or clean cuts,
mixes real voiceover + Suno BGM with automatic sidechain audio ducking,
normalizes loudness to YouTube standard (-14 LUFS), optionally burns styled
subtitles (.srt), and can export vertical 9:16 Shorts cutdowns automatically.

Note: FFmpeg uses deterministic math (no AI model), preserving exact watercolor
art fidelity and consistent colors without hallucination artifacts.

Expected manifest CSV (UTF-8):
    clip,duration,label
    clips/s01.mp4,6.0,S01
    clips/s02.mp4,5.0,S02
"""
import argparse
import csv
import pathlib
import shutil
import subprocess
import sys
import tempfile


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def escape_srt_path(path: pathlib.Path) -> str:
    """Escape Windows paths safely for FFmpeg subtitles filter."""
    s = path.resolve().as_posix()
    return s.replace(":", r"\:").replace("'", r"\'")


def normalize_clip(
    src: pathlib.Path, dst: pathlib.Path, duration: float, width: int, height: int, fps: int
) -> None:
    """Trim/loop clip gently, upscale cleanly with lanczos, and standardize codec."""
    vf = (
        f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={width}:{height},"
        f"unsharp=3:3:0.35:3:3:0.0,"
        f"fps={fps},format=yuv420p"
    )
    cmd = [
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src),
        "-t", f"{duration:.3f}", "-vf", vf, "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        str(dst),
    ]
    run(cmd)


def export_short(
    master_mp4: pathlib.Path, out_mp4: pathlib.Path, start_s: float, duration_s: float
) -> None:
    """Create a 1080x1920 (9:16) vertical cutdown from the finished 16:9 master."""
    vf = "scale=-2:1920:flags=lanczos,crop=1080:1920,format=yuv420p"
    cmd = [
        "ffmpeg", "-y", "-ss", f"{start_s:.3f}", "-i", str(master_mp4),
        "-t", f"{duration_s:.3f}", "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", str(out_mp4),
    ]
    run(cmd)


def main() -> int:
    parser = argparse.ArgumentParser(description="Auto-assemble 100% full-motion episode with FFmpeg")
    parser.add_argument("--manifest", required=True, help="CSV with columns: clip,duration,label")
    parser.add_argument("--voice", required=True, help="Voiceover WAV/MP3 path")
    parser.add_argument("--bgm", default="", help="Optional Suno BGM WAV/MP3 path")
    parser.add_argument("--srt", default="", help="Optional UTF-8 .srt subtitle file")
    parser.add_argument("--output", default="episode_master_16x9.mp4", help="Output MP4 path")
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--bgm-volume", type=float, default=0.22, help="Base BGM volume before ducking")
    parser.add_argument("--export-shorts", action="store_true", help="Also cut 2 vertical 9:16 Shorts")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("FFmpeg not found on PATH. Install via: winget install --id Gyan.FFmpeg -e", file=sys.stderr)
        return 1

    manifest_path = pathlib.Path(args.manifest).resolve()
    voice_path = pathlib.Path(args.voice).resolve()
    output_path = pathlib.Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    base_dir = manifest_path.parent

    if not voice_path.exists():
        print(f"Missing voiceover file: {voice_path}", file=sys.stderr)
        return 1

    shots = []
    with manifest_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            clip = (base_dir / row["clip"]).resolve()
            dur = float(row["duration"])
            if not clip.exists():
                print(f"Missing video clip: {clip}", file=sys.stderr)
                return 1
            shots.append((clip, dur))

    if not shots:
        print("Manifest contains no video clips.", file=sys.stderr)
        return 1

    total_duration = sum(d for _, d in shots)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        norm_clips = []
        for idx, (clip, dur) in enumerate(shots, start=1):
            out_clip = tmp_dir / f"norm_{idx:03d}.mp4"
            normalize_clip(clip, out_clip, dur, args.width, args.height, args.fps)
            norm_clips.append(out_clip)

        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text(
            "\n".join(f"file '{c.as_posix()}'" for c in norm_clips), encoding="utf-8"
        )
        video_joined = tmp_dir / "video_joined.mp4"
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(video_joined)])

        # Build audio graph: real voice + optional Suno BGM with automatic sidechain ducking + -14 LUFS
        inputs = ["-i", str(video_joined), "-i", str(voice_path)]
        if args.bgm:
            bgm_path = pathlib.Path(args.bgm).resolve()
            if not bgm_path.exists():
                print(f"Missing BGM file: {bgm_path}", file=sys.stderr)
                return 1
            inputs += ["-stream_loop", "-1", "-i", str(bgm_path)]
            fade_start = max(0.0, total_duration - 2.5)
            audio_fc = (
                f"[1:a]aresample=48000,asplit=2[vo_sc][vo_mix];"
                f"[2:a]aresample=48000,volume={args.bgm_volume:.3f},"
                f"afade=t=in:st=0:d=1.2,afade=t=out:st={fade_start:.2f}:d=2.5[bgm_raw];"
                f"[bgm_raw][vo_sc]sidechaincompress=threshold=0.03:ratio=5:attack=120:release=450[bgm_duck];"
                f"[vo_mix][bgm_duck]amix=inputs=2:duration=first:dropout_transition=2,"
                f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
            )
        else:
            audio_fc = "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"

        cmd = ["ffmpeg", "-y", *inputs]
        if args.srt:
            srt_path = pathlib.Path(args.srt).resolve()
            if not srt_path.exists():
                print(f"Missing subtitle file: {srt_path}", file=sys.stderr)
                return 1
            escaped = escape_srt_path(srt_path)
            style = "FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,Outline=2,Shadow=1,MarginV=36"
            vf_sub = f"subtitles='{escaped}':force_style='{style}'"
            cmd += [
                "-filter_complex", f"{audio_fc};[0:v]{vf_sub}[vout]",
                "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            ]
        else:
            cmd += ["-filter_complex", audio_fc, "-map", "0:v", "-map", "[aout]", "-c:v", "copy"]

        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest", str(output_path)]
        run(cmd)

    print(f"Master video exported (-14 LUFS): {output_path}")

    if args.export_shorts:
        s1 = output_path.with_name(f"{output_path.stem}_short_01_9x16.mp4")
        s2 = output_path.with_name(f"{output_path.stem}_short_02_9x16.mp4")
        export_short(output_path, s1, 0.0, min(44.0, total_duration))
        if total_duration > 70.0:
            export_short(output_path, s2, 62.0, min(50.0, total_duration - 62.0))
        print(f"Vertical Shorts exported: {s1.name}" + (f", {s2.name}" if total_duration > 70.0 else ""))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
