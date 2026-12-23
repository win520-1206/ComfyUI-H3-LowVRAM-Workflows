# Install and run on an 8 GB GPU

The measured system uses an RTX 5070 Laptop with 8 GB VRAM and approximately 32 GB system RAM. See the [tested versions and seven download links](installation.md) and [machine-readable manifest](../models-manifest.json). Use the version of ComfyUI containing the MiniMax H3 nodes, the listed KJNodes build and its requirements. The test environment uses Comfy Kitchen attention with `--use-ck-attention`. In Aki, add `comfyui-kjnodes` to the allowlist if you use one. Restart after installation.

## Choose five weights per workflow

| Mode | Model in models/diffusion_models | Adapter in models/loras |
|---|---|---|
| Text, first frame, first and last frames | FL2VA pruned INT8 ConvRot | FL2V Turbo v1.0, 768p 8-step ComfyUI |
| Multiple references | Ref2VA pruned INT8 ConvRot | Ref2V Turbo v1.1, 768p 8-step ComfyUI |

All four modes share the 32B NVFP4 AWQ encoder in `models/text_encoders` and two VAEs in `models/vae` (INT8 video and FP32 audio). Keep the original filenames. The full set uses about 60.5 GiB. Read [third-party terms](../THIRD_PARTY_NOTICES.md) before downloading.

Run from this repository with Python 3.10 or later. Replace the sample path with the directory containing main.py. The second command requires a running server on the specified loopback port.

```sh
python tools/check_environment.py --comfy "D:/ComfyUI" --mode t2v
python tools/check_environment.py --comfy "D:/ComfyUI" --port 8188 --sha256
```

The first command checks default paths and file sizes. The second checks registered nodes and hashes for all modes. Custom model paths need manual verification. A successful check still requires a real generation to confirm driver, kernel and memory compatibility.

## First run

1. Start ComfyUI through Aki or your usual launcher. Import [text to video](../workflows/01_text_to_video.json).
2. In group 01, keep 1344 × 768, 124 frames and the fixed seed. Keep the three integer controls fixed. Group 02 contains the prompt.
3. Generate one clip. Expect about 5.17 seconds at 24 fps, saved under `output/H3_video/t2v/audio_00001_.mp4` with an incrementing counter. Select each SaveVideo node and press Ctrl+M to toggle it. For silent only, disable audio and enable silent. Both outputs share sampling.
4. For [first frame](../workflows/02_image_to_video.json) or [first and last frames](../workflows/03_first_last_frame.json), replace all missing image placeholders. Group 03 applies a shared aspect ratio. Choose crop to fill the frame or pad to preserve the whole image. Disable both save nodes and run to inspect previews alone. Re-enable at least one save node for a video.
5. For [multiple references](../workflows/04_reference_to_video.json), upload the subject as Picture 1 and the environment as Picture 2. Adapt the [prompt](prompts.md) to the actual images. The second reference may have limited influence on composition.

## Tuning and troubleshooting

Keep Euler/simple, eight steps, LoRA strength 1 and video/audio shifts 6/3. FFN and attention chunks start at 4/4. Increasing them reduces some temporary allocations at the cost of extra work. The 0.2 memory factor affects the allocation estimate. It is not a VRAM percentage.

Change frame count in group 01 and update the prompt timeline, including the last frame. The model rounds up to 17n+5. At 24 fps, 158 frames play for 6.58 s, 192 for 8 s and 243 for 10.125 s. Try 16/16 chunks for 243 frames. See [validation records](validation.json) for measured coverage.

For missing nodes, check the core revision and KJNodes import log. If memory runs out, restore 124 frames, close GPU-intensive programs and run one job at a time. Check available system RAM and paging before retrying. For a preview without a video, check the save node modes.

MP4 files may embed the workflow, prompts and input names. With FFmpeg and ffprobe on PATH, run `python tools/share_video.py original.mp4 public.mp4` to create a separate remuxed copy. Review its content before sharing.

## Contributor checks

```sh
python tools/validate.py
python -m unittest discover -s tools
```

These offline checks cover graph wiring, model pairing, defaults, checksums of the JSON files, local links and selected common mistakes. They do not run the model.
