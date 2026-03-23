#!/usr/bin/env python3
"""
Prepare local media for audio-first decomposition.

Outputs:
- analysis_audio.wav
- media_manifest.json
- optional screenshots/
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def run_capture(cmd: list[str]) -> str:
    return subprocess.check_output(cmd, text=True).strip()


def probe_media(input_path: Path) -> dict:
    raw = run_capture(
        [
            "ffprobe",
            "-v",
            "error",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(input_path),
        ]
    )
    return json.loads(raw)


def detect_media_type(probe: dict) -> str:
    for stream in probe.get("streams", []):
        codec_type = stream.get("codec_type")
        if codec_type == "video":
            return "video"
    return "audio"


def parse_screenshot_times(raw: str | None, duration_sec: float, screenshot_count: int) -> list[float]:
    if raw:
        values = []
        for part in raw.split(","):
            part = part.strip()
            if not part:
                continue
            values.append(float(part))
        return sorted(set(v for v in values if 0 <= v <= duration_sec))

    if screenshot_count <= 0:
        return []

    step = duration_sec / (screenshot_count + 1)
    return [round(step * index, 3) for index in range(1, screenshot_count + 1)]


def extract_audio(input_path: Path, output_path: Path) -> None:
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(output_path),
        ]
    )


def extract_screenshots(input_path: Path, screenshots_dir: Path, times: list[float]) -> list[dict]:
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for index, timestamp in enumerate(times, start=1):
        output_path = screenshots_dir / f"shot_{index:02d}_{timestamp:.3f}s.jpg"
        run(
            [
                "ffmpeg",
                "-y",
                "-ss",
                str(timestamp),
                "-i",
                str(input_path),
                "-frames:v",
                "1",
                "-update",
                "1",
                "-q:v",
                "2",
                str(output_path),
            ]
        )
        items.append({"timestamp": timestamp, "image_path": str(output_path)})
    return items


def build_manifest(
    input_path: Path,
    media_type: str,
    probe: dict,
    audio_path: Path,
    screenshots: list[dict],
) -> dict:
    format_info = probe.get("format", {})
    duration_sec = float(format_info.get("duration", 0))
    size_bytes = int(format_info.get("size", 0))

    return {
      "source_path": str(input_path),
      "media_type": media_type,
      "duration_sec": duration_sec,
      "size_bytes": size_bytes,
      "audio_path": str(audio_path),
      "screenshots": screenshots,
      "streams": [
          {
              "index": stream.get("index"),
              "codec_type": stream.get("codec_type"),
              "codec_name": stream.get("codec_name"),
              "sample_rate": stream.get("sample_rate"),
              "channels": stream.get("channels"),
              "width": stream.get("width"),
              "height": stream.get("height"),
          }
          for stream in probe.get("streams", [])
      ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare media for audio-first teardown.")
    parser.add_argument("input_path", help="Path to a local audio or video file")
    parser.add_argument("--output-dir", required=True, help="Directory for extracted assets")
    parser.add_argument(
        "--screenshots",
        help="Comma-separated timestamps in seconds for manual visual anchors",
    )
    parser.add_argument(
        "--screenshot-count",
        type=int,
        default=0,
        help="Evenly sample this many screenshots across the duration",
    )
    args = parser.parse_args()

    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    probe = probe_media(input_path)
    media_type = detect_media_type(probe)
    duration_sec = float(probe.get("format", {}).get("duration", 0))

    audio_path = output_dir / "analysis_audio.wav"
    extract_audio(input_path, audio_path)

    screenshot_times = parse_screenshot_times(args.screenshots, duration_sec, args.screenshot_count)
    screenshots = []
    if media_type == "video" and screenshot_times:
        screenshots = extract_screenshots(input_path, output_dir / "screenshots", screenshot_times)

    manifest = build_manifest(input_path, media_type, probe, audio_path, screenshots)
    manifest_path = output_dir / "media_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=True, indent=2) + "\n")

    print(json.dumps({"manifest_path": str(manifest_path), "audio_path": str(audio_path)}, ensure_ascii=True))


if __name__ == "__main__":
    main()
