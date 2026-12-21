"""Validate rendered videos against the five-second contract using ffprobe."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def probe(path: Path) -> dict:
    command = [
        "ffprobe",
        "-v",
        "error",
        "-count_frames",
        "-show_streams",
        "-show_format",
        "-of",
        "json",
        str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe failed")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("ffprobe returned invalid JSON") from exc


def validate_video(
    video: Path,
    *,
    duration: float = 5.0,
    fps: float = 24.0,
    width: int = 1920,
    height: int = 1080,
    frames: int = 120,
    allow_audio: bool = False,
) -> dict:
    if not video.is_file():
        return {"status": "fail", "error": f"File not found: {video}"}
    try:
        data = probe(video)
    except (OSError, RuntimeError) as exc:
        return {"status": "fail", "error": str(exc)}

    streams = data.get("streams", [])
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    if not video_streams:
        return {"status": "fail", "error": "No video stream found"}

    stream = video_streams[0]
    fmt = data.get("format", {})
    measured_duration = float(fmt.get("duration", stream.get("duration", 0.0)) or 0.0)
    fps_text = stream.get("avg_frame_rate") or stream.get("r_frame_rate") or "0/1"
    try:
        measured_fps = float(Fraction(fps_text))
    except (ValueError, ZeroDivisionError):
        measured_fps = 0.0
    measured_frames = int(stream.get("nb_read_frames", stream.get("nb_frames", 0)) or 0)
    measured_width = int(stream.get("width", 0) or 0)
    measured_height = int(stream.get("height", 0) or 0)

    checks = {
        "duration": abs(measured_duration - duration) <= 0.001,
        "fps": abs(measured_fps - fps) <= 0.01,
        "resolution": measured_width == width and measured_height == height,
        "frame_count": measured_frames == frames,
        "audio_disabled": allow_audio or len(audio_streams) == 0,
    }
    return {
        "status": "pass" if all(checks.values()) else "fail",
        "file": str(video.resolve()),
        "measured": {
            "duration_seconds": measured_duration,
            "fps": measured_fps,
            "frame_count": measured_frames,
            "width": measured_width,
            "height": measured_height,
            "codec_name": stream.get("codec_name"),
            "pix_fmt": stream.get("pix_fmt"),
            "audio_stream_count": len(audio_streams),
        },
        "expected": {
            "duration_seconds": duration,
            "fps": fps,
            "frame_count": frames,
            "width": width,
            "height": height,
            "audio_allowed": allow_audio,
        },
        "checks": checks,
        "note": "Media metadata validation only; visual/acting review and editable-project reopen remain required.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--duration", type=float, default=5.0)
    parser.add_argument("--fps", type=float, default=24.0)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--frames", type=int, default=120)
    parser.add_argument("--allow-audio", action="store_true")
    args = parser.parse_args(argv)
    report = validate_video(
        args.video,
        duration=args.duration,
        fps=args.fps,
        width=args.width,
        height=args.height,
        frames=args.frames,
        allow_audio=args.allow_audio,
    )
    print(json.dumps(report, indent=2))
    return 0 if report.get("status") == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
