"""Inspect portrait delivery metadata offline."""
import json
from fractions import Fraction


def analyze(text):
    data = json.loads(text)
    if not isinstance(data, dict) or not isinstance(data.get("streams"), list):
        raise ValueError("Expected an ffprobe streams array")
    streams = data["streams"]
    if any(not isinstance(s, dict) for s in streams):
        raise ValueError("Invalid stream")
    video = next((s for s in streams if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if video is None:
        raise ValueError("No video track")
    w, h = int(video["width"]), int(video["height"])
    if min(w, h) <= 0:
        raise ValueError("Invalid dimensions")
    rotation = next((d["rotation"] for d in video.get("side_data_list", [])
                     if "rotation" in d), video.get("tags", {}).get("rotate", 0))
    if int(rotation) % 90:
        raise ValueError("Only quarter turns supported")
    if int(rotation) % 180:
        w, h = h, w
    rate = video.get("avg_frame_rate", "0/0")
    fps = None if rate in ("0/0", "N/A") else float(Fraction(rate))
    warnings = []
    if w * 16 != h * 9:
        warnings.append("Aspect ratio differs from 9:16")
    if w < 1080 or h < 1920:
        warnings.append("Below target dimensions")
    if not any(s.get("codec_type") == "audio" for s in streams):
        warnings.append("No audio stream")
    return dict(width=w, height=h, fps=fps, warnings=warnings)

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
