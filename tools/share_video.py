"""Remux an MP4 for sharing, then verify that private metadata was removed."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--ffprobe", default="ffprobe")
    args = parser.parse_args()
    if not args.source.is_file() or args.destination.exists() or args.destination.suffix.lower() != ".mp4":
        parser.error("Choose an existing input and a new .mp4 output")
    if not all(shutil.which(x) for x in (args.ffmpeg, args.ffprobe)):
        parser.error("Install FFmpeg and ffprobe or specify their paths")
    subprocess.run([args.ffmpeg, "-v", "error", "-nostdin", "-n", "-i", str(args.source.resolve()),
                    "-map", "0:v:0", "-map", "0:a:0?", "-map_metadata", "-1", "-map_metadata:s", "-1",
                    "-map_chapters", "-1", "-c", "copy", "-metadata", "comment=AI-generated with MiniMax H3",
                    "-movflags", "+faststart", str(args.destination.resolve())], check=True)
    def inspect(file):
        data = json.loads(subprocess.check_output([args.ffprobe, "-v", "error", "-show_streams", "-show_format",
                                                  "-of", "json", str(file.resolve())]))
        tracks = [(s["codec_type"], s["codec_name"], s.get("nb_frames")) for s in data["streams"]
                  if s["codec_type"] in ("audio", "video")]
        return sorted(tracks), data
    before, _ = inspect(args.source)
    after, data = inspect(args.destination)
    tags = [item.get("tags", {}) for item in [data["format"], *data["streams"]]]
    if before != after or any(k.lower() in ("prompt", "workflow") for tag in tags for k in tag):
        raise SystemExit("Verification failed. Do not share this output.")
    print("Stream inventory matches. No prompt/workflow tags found. Review visible and audible content before sharing.")


if __name__ == "__main__":
    main()
