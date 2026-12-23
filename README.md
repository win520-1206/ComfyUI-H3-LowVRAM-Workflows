# MiniMax H3 低显存八步LoRA工作流｜8GB显存实测

[English overview](README.en.md) · [下载稳定版 v1.2.0](https://github.com/win520-1206/ComfyUI-H3-LowVRAM-Workflows/releases/tag/v1.2.0)

适用于ComfyUI的MiniMax H3原生768p八步LoRA工作流，提供文生视频、单首帧、首尾帧、多参考四个入口及有声／无声保存分支。

| 项目 | 当前配置 |
|---|---|
| 实测显卡 | RTX 5070 Laptop，8GB显存 |
| 系统内存 | 约32GB，八步样例系统已用内存采样峰值约30.5 GiB |
| 默认输出 | 原生1344×768、124帧、24fps，约5.17秒 |
| 采样 | 8步、Euler/simple、LoRA强度1、视频／音频shift 6/3 |
| 文生、单首帧、首尾帧 | FL2VA INT8主模型＋FL2VA Turbo v1.0 768p八步LoRA |
| 多参考 | Ref2VA INT8主模型＋Ref2VA Turbo v1.1 768p八步LoRA |
| 编码与解码 | 32B NVFP4 AWQ编码器、INT8视频VAE、FP32音频VAE |
| 低显存配置 | 前馈分块、注意力头分块、采样显存预留 |

## 四种生成模式

| 工作流 | 输入 | 用途 |
|---|---|---|
| [文生视频](workflows/01_text_to_video.json) | 提示词 | 从文字生成画面与声音 |
| [单首帧](workflows/02_image_to_video.json) | 首帧＋提示词 | 从指定画面开始运动 |
| [首尾帧](workflows/03_first_last_frame.json) | 起止两帧＋提示词 | 生成两帧之间的变化 |
| [多参考](workflows/04_reference_to_video.json) | 人物、场景参考＋提示词 | 组合不同参考特征 |

## 快速开始

v1.2.0 将尺寸、帧数和种子集中在「01 镜头设置」。单首帧与首尾帧新增等比裁剪、补边和构图预览。已有 v1.1.0 全套权重的用户可以直接复用，请确认 KJNodes 提供 ImageResizeKJv2。

1. 按安装说明准备ComfyUI、KJNodes和匹配的INT8 ConvRot运行环境。
2. 下载所需主模型、编码器、VAE及对应任务的八步LoRA。完整四模式共七份权重，约60.5 GiB。
3. 秋叶用户通过绘世启动器一键启动。已有ComfyUI用户按自己的方式启动，再导入所需JSON。
4. 在绿色区「01」改帧数和种子，在「02」改提示词。带图片入口的模式先上传自己的图片，保持Picture编号对应。
5. 单首帧和首尾帧可用 crop 等比裁剪或 pad 补边。确认构图后使用默认1344×768、124帧、8步及分块4/4完成首次生成。

默认保存有声MP4。选中保存节点，按Ctrl+M切换有声或无声分支。[安装与模型下载](docs/installation.md) · [操作与调参](docs/usage.md)

[只读环境自检](docs/installation.md#下载完整性) · [镜头模板](docs/prompts.md) · [导出分享版](docs/usage.md#分享视频) · [English setup](docs/guide.en.md)

## v1.2.0 四模式实测

2026 年 12 月 22 日，RTX 5070 Laptop 8GB，约 32GB 内存。每种模式均按 1344×768、124 帧、24 fps、八步、种子 20261107 生成一次，同时保存有声和无声 MP4。

| 模式 | 双输出总耗时（分:秒） | 系统已用内存峰值 | 整卡显存峰值 |
|---|---:|---:|---:|
| 文生视频 | 9:02 | 29.834 GiB | 7663 MiB |
| 单首帧 | 9:50 | 30.529 GiB | 7407 MiB |
| 首尾帧 | 10:32 | 29.916 GiB | 7363 MiB |
| 多参考 | 10:28 | 30.074 GiB | 7680 MiB |

四组均通过视频完整解码和音轨检查，同组有声与无声视频的 124 帧 RGB 哈希一致。显卡出现温度降频，单首帧期间还执行了权重校验。耗时只代表该次运行，不能据此计算版本加速比。[测试细节](docs/benchmarks.md) · [验证数据](docs/validation.json)

四条样片均通过维护者的主观画质验收。每种模式仅测试一个提示词和种子。多参考样例中，第二张相似场景图对布局的影响有限。中文对白、连续运行和其他硬件仍待验证。

## 低显存与时长

| 参数 | 默认约5秒 | 约10秒的调节起点 |
|---|---:|---:|
| width × height | 1344×768 | 1344×768 |
| length | 124 | 243 |
| fps | 24 | 24 |
| steps | 8 | 8 |
| 前馈chunks | 4 | 16 |
| attention head_chunks | 4 | 16 |
| memory_usage_factor | 0.2 | 0.2 |

约10秒配置待本机完整验证。增加帧数会提高计算和内存需求，耗时无法按时长直接线性外推。改变帧数后，同步更新提示词时间，首尾帧模式还需更新尾帧时刻。

## 八步文生样例（v1.1.0 历史样片）

https://github.com/user-attachments/assets/26443a8b-0c2a-499d-9dd7-8aa4bad88d6c

AI生成，原生1344×768、124帧、24fps、FL2VA v1.0八步LoRA，完整耗时8分44秒。[下载样例视频](examples/ai-generated-t2v-8step.mp4) · [素材来源说明](examples/README.md)

## 外部收录与提及

| 日期 | 来源 | 提及内容 |
|---|---|---|
| 2026-11-11 | [VFX DESK — 第75号 VFX・AI・CG 日报](https://vfx-desk.com/daily/75) | 收录四种MiniMax H3 ComfyUI工作流，介绍仓库记录的8GB显存测试配置与生成表现 |
| 2026-11-11 | [Fervor Creative AI — Creative AI Briefing](https://fervorcreativeai.com/briefings/2026-11-11-0512/) | 在“Open and local”板块介绍本项目的四种生成模式及低显存运行记录 |
| 2026-11-12 | [.neurocartel — AI video upscaling on your own GPU](https://specialinfluencers.com/en/blog/recavsr-comfyui-local-video-upscale) | 在本地AI视频工作流专题中提及本项目，并引用Fervor的低显存运行介绍 |

文章内容反映其发布时引用的项目版本，当前配置与实测结果请参阅本仓库的[实测说明](docs/benchmarks.md)。

## 许可与致谢

原创编排、原创提示词和文档采用MIT。模型、节点、第三方许可材料和媒体遵循各自上游条款。H3及Turbo模型仓库标注H3社区许可，包含地域和用途条件，使用前阅读完整原文。[MIT](LICENSE) · [第三方来源](THIRD_PARTY_NOTICES.md) · [H3许可](licenses/MiniMax-H3-LICENSE.txt)

感谢MiniMax、Comfy-Org、LightX2V／ModelTC、Kijai和Qwen。Powered by MiniMax H3。
