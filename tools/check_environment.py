"""Read-only inventory. No imports from ComfyUI or third-party packages."""
import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = ("t2v", "i2v", "fl2v", "ref2v")


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            sha.update(block)
    return sha.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comfy", type=Path, required=True, help="ComfyUI directory containing main.py")
    parser.add_argument("--port", type=int, help="Check live nodes on 127.0.0.1 as well")
    parser.add_argument("--sha256", action="store_true", help="Read all selected weights")
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    modes = [args.mode] if args.mode else MODES
    if not (args.comfy / "main.py").is_file():
        parser.error("Expected the directory containing ComfyUI main.py")
    missing = set()
    for row in json.loads((ROOT / "models-manifest.json").read_bytes()):
        affected = set(modes).intersection(row["required_by"])
        if not affected:
            continue
        path = args.comfy / row["directory"] / row["filename"]
        state = "OK"
        if not path.is_file():
            state = "MISSING"
        elif path.stat().st_size != row["size_bytes"]:
            state = "SIZE MISMATCH"
        elif args.sha256 and digest(path) != row["sha256"]:
            state = "HASH MISMATCH"
        if state != "OK":
            missing.update(affected)
        print(f"[{state}] {path}", flush=True)
    nodes = None
    if args.port:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open(f"http://127.0.0.1:{args.port}/object_info", timeout=30) as response:
                nodes = json.load(response)
        except (OSError, ValueError) as exc:
            parser.error(f"Cannot query ComfyUI on port {args.port} ({exc})")
    for mode, file in zip(MODES, sorted((ROOT / "workflows").glob("*.json"))):
        if mode not in modes:
            continue
        if nodes is not None:
            required = {n["type"] for n in json.loads(file.read_bytes())["nodes"]} - {"MarkdownNote"}
            absent = required.difference(nodes)
            if absent:
                print(f"[MISSING NODES] {mode} {sorted(absent)}")
                missing.add(mode)
        print(mode, "INCOMPLETE" if mode in missing else "CHECKS PASSED")
    print("Checked default paths and sizes. SHA256:", args.sha256, "Live nodes:", nodes is not None)
    print("CUDA kernels, VRAM capacity and generation require a real run.")
    return int(bool(missing))


if __name__ == "__main__":
    sys.exit(main())
