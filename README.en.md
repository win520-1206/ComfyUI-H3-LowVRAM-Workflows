# MiniMax H3 Low-VRAM 8-Step LoRA Workflows — Tested on an 8GB GPU

[完整中文说明](README.md)

Four native-768p ComfyUI workflows for an RTX 5070 Laptop 8GB GPU with approximately 32GB system RAM.

| Mode | Model and acceleration |
|---|---|
| Text-to-video, first frame, first/last frame | FL2VA INT8 + FL2VA Turbo v1.0 768p 8-step LoRA |
| Reference-to-video | Ref2VA INT8 + Ref2VA Turbo v1.1 768p 8-step LoRA |

Defaults are 1344×768, 124 frames, 24 fps, 8 steps, Euler/simple, LoRA strength 1 and video/audio shifts 6/3. Both audio and silent save branches are included.

v1.2.0 groups width, height, frame count and seed in one place. First-frame and first/last-frame workflows now preview proportional crops or padded images. Existing v1.1.0 weights work with this release. Check that KJNodes provides ImageResizeKJv2.

[English installation and troubleshooting](docs/guide.en.md) · [Shot templates](docs/prompts.md)

## v1.2.0 measurements · December 22, 2026

One 124-frame run per mode with audio and silent MP4 outputs enabled together.

| Mode | Wall time (mm:ss) | System RAM peak | GPU memory peak |
|---|---:|---:|---:|
| Text | 9:02 | 29.834 GiB | 7663 MiB |
| First frame | 9:50 | 30.529 GiB | 7407 MiB |
| First and last frames | 10:32 | 29.916 GiB | 7363 MiB |
| Multiple references | 10:28 | 30.074 GiB | 7680 MiB |

The maintainer accepted the visual quality of all four samples. All eight files decoded successfully, with identical video frames within each pair. Thermal throttling and background disk activity limit timing comparisons. The second similar studio reference had limited influence on the layout. Dialogue, repeated runs and other hardware still need validation. [Validation data](docs/validation.json)

## Getting started

1. Follow the pinned environment, model and KJNodes instructions.
2. Download the base weights and the task-matched ComfyUI-format Turbo LoRA. Seven files cover all four modes, approximately 60.5 GiB.
3. Start ComfyUI through the Aki launcher or your existing environment, then import a workflow JSON.
4. Upload your own reference images and keep Picture labels aligned with the prompt.
5. Start with 124 frames, FFN chunks 4, head_chunks 4 and memory_usage_factor 0.2.

Select a SaveVideo node and press Ctrl+M to enable or disable that output. For a proposed 243-frame setup, use chunks 16/16 and retain the other sampling settings. The 243-frame eight-step configuration needs full validation.

[Installation](docs/installation.md) · [Usage](docs/usage.md) · [Measurements](docs/benchmarks.md) · [Download release](https://github.com/win520-1206/ComfyUI-H3-LowVRAM-Workflows/releases/tag/v1.2.0)

## Coverage & Mentions

| Date | Source | Mention |
|---|---|---|
| 2026-11-11 | [VFX DESK — VFX / AI / CG Daily No. 75](https://vfx-desk.com/daily/75) | Listed the four MiniMax H3 ComfyUI workflows and summarized the repository's reported 8GB VRAM configuration and generation results |
| 2026-11-11 | [Fervor Creative AI — Creative AI Briefing](https://fervorcreativeai.com/briefings/2026-11-11-0512/) | Featured the four generation modes and reported low-VRAM runs in its “Open and local” section |
| 2026-11-12 | [.neurocartel — AI video upscaling on your own GPU](https://specialinfluencers.com/en/blog/recavsr-comfyui-local-video-upscale) | Mentioned the project in an overview of local AI video workflows, citing Fervor's low-VRAM coverage |

These articles reflect the project versions available when they were published. See the repository's [benchmark notes](docs/benchmarks.md) for the current configuration and measured results.

## Example and licensing

[Download the v1.1.0 AI-generated eight-step T2V sample](examples/ai-generated-t2v-8step.mp4)

Original workflow arrangement, original prompts and documentation are MIT-licensed where the contributor has the right to license them. Models, software and media follow their applicable upstream terms. Read the H3 Community License, including its territory and use conditions.

[MIT](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [H3 license](licenses/MiniMax-H3-LICENSE.txt)

Powered by MiniMax H3. Thanks to MiniMax, Comfy-Org, LightX2V / ModelTC, Kijai and Qwen.
