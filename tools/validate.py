"""Offline validation of the public ComfyUI workflows. Python 3.10+."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = ("t2v", "i2v", "fl2v", "ref2v")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(graph, mode, weights):
    nodes = {n["id"]: n for n in graph["nodes"]}
    links = {l[0]: l for l in graph["links"]}
    require(len(nodes) == len(graph["nodes"]), "duplicate node ID")
    require(len(links) == len(graph["links"]), "duplicate link ID")
    require(max(nodes) <= graph["last_node_id"] and max(links) <= graph["last_link_id"], "stale IDs")
    for k, a, b, c, d, t in links.values():
        require(a in nodes and c in nodes and min(b, d) >= 0, f"bad endpoint {k}")
        src, dst = nodes[a]["outputs"][b], nodes[c]["inputs"][d]
        require(k in src["links"] and dst["link"] == k, f"broken link {k}")
        require(t == src["type"] == dst["type"], f"wrong port type {k}")
    for i, n in nodes.items():
        for j, port in enumerate(n["inputs"]):
            k = port.get("link")
            if k is not None:
                require(links[k][3:5] == [i, j], f"orphan input {i}")
        for j, port in enumerate(n["outputs"]):
            for k in port.get("links") or []:
                require(links[k][1:3] == [i, j], f"orphan output {i}")

    def source(i, field):
        k = next(p["link"] for p in nodes[i]["inputs"] if p["name"] == field)
        return links[k][1]

    def values(i):
        return nodes[i]["widgets_values"]

    for i, n in nodes.items():
        if n["type"] not in ("SaveVideo", "MarkdownNote"):
            require(n["mode"] == 0, f"disabled node {i}")
    require(nodes[7]["type"] == ("MiniMaxH3ReferenceToVideo" if mode == "ref2v" else "MiniMaxH3ImageToVideo"), "wrong conditioning")
    expected = {row["filename"] for row in weights if mode in row["required_by"]}
    require({values(i)[0] for i in [1, 2, 3, 4, 37]} == expected, "wrong weights")
    require(values(37)[1] == 1 and values(10) == ["euler"] and values(11) == ["simple", 8, 1], "sampling")
    require(values(30) == [6, 3] and values(31) == [4, 4096] and values(32) == [4] and values(34) == [.2], "VRAM or shift")
    require([values(i)[0] for i in (40, 41, 42)] == [1344, 768, 124], "default dimensions")
    require([source(7, p) for p in ("width", "height", "length")] == [40, 41, 42], "dimension routing")
    require([source(i, "model") for i in (37, 31, 32, 34, 30, 8, 11)] == [1, 37, 31, 32, 34, 30, 30], "model chain")
    require(nodes[17]["mode"] == 0 and nodes[36]["mode"] == 2, "default output")
    for i, label in [(17, "audio"), (36, "silent")]:
        require(values(i)[0] == f"H3_video/{mode}/{label}" and values(i-1)[0] == 24, "output path or fps")
        require(source(i, "video") == i-1 and source(i-1, "images") == 14, "output wiring")
    require(source(16, "audio") == 15 and not any(p.get("link") for p in nodes[35]["inputs"] if p["name"] == "audio"), "audio")
    images = [values(i)[0] for i in [24, 26] if i in nodes]
    require(images == dict(t2v=[], i2v=["first_frame.png"], fl2v=["first_frame.png","last_frame.png"],
                           ref2v=["subject_reference.png","scene_reference.png"])[mode], "image placeholders")
    if mode == "ref2v":
        require([source(7, f"ref_images.ref_image_{j}") for j in range(2)] == [24, 26], "reference routing")
    else:
        for j, field in enumerate(("first_frame", "last_frame")[:len(images)]):
            a = 50 + j
            require(source(7, field) == source(60+j, "images") == a, "preview mismatch")
            require([source(a, p) for p in ("image", "width", "height")] == [24+j*2,40,41], "crop wiring")
            require(values(a)[3] == "crop", "aspect ratio")
    for i, n in nodes.items():
        named = n.get("widgets_values_named", {})
        # The frontend also serializes a hidden legacy codec field on SaveVideo.
        if named and n["type"] != "SaveVideo":
            require(list(named.values()) == values(i), f"conflicting widget defaults {i}")


def main():
    weights = json.loads((ROOT / "models-manifest.json").read_bytes())
    require(len(weights) == 7 and all(re.fullmatch("[0-9a-f]{64}", w["sha256"]) for w in weights), "manifest")
    files = sorted((ROOT / "workflows").glob("*.json"))
    require(len(files) == 4, "expected four workflows")
    records = json.loads((ROOT / "docs/validation.json").read_bytes())["workflows"]
    for f, mode, record in zip(files, MODES, records, strict=True):
        validate(json.loads(f.read_bytes()), mode, weights)
        require(record["workflow"] == f.name and hashlib.sha256(f.read_bytes().replace(b"\r\n",b"\n")).hexdigest() == record["sha256"], "outdated validation record")
        print(mode, "OK")
    for f in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("examples/*.md")]:
        for target in re.findall(r"\]\(([^)]+)\)", f.read_text("utf8")):
            if "://" not in target:
                require((f.parent / target.split("#")[0]).exists(), f"missing {target}")
    for f in files + [ROOT / "models-manifest.json", *ROOT.glob("*.md"), *ROOT.glob("docs/*.*"), *ROOT.glob("examples/*.md")]:
        require(not re.search(r"(?i)[a-z]:[\\/]+users[\\/]|/home/[^/]+/|gh[pousr]_[a-z0-9]{30,}|hf_[a-z0-9]{25,}|-----BEGIN .*PRIVATE KEY", f.read_text("utf8")), f"check personal data in {f.name}")


if __name__ == "__main__":
    main()
