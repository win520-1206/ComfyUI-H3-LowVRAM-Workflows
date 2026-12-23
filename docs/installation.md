# 安装与模型下载

## 已验证环境

| 组件 | 固定版本或提交 |
|---|---|
| 操作系统 | Windows |
| 显卡 | NVIDIA RTX 5070 Laptop，8GB |
| 系统内存 | 约 32GB |
| NVIDIA 驱动 | 621.01 |
| ComfyUI | `1332fabfcc507aa7c548cd5152071ed494c207e8` |
| ComfyUI 前端 | 1.58.5 |
| KJNodes | 1.5.3，`ab72eda7ffad6280422d71ab7d54d3fb87c0ba18` |
| PyTorch | 2.13.0+cu130 |
| Comfy Kitchen | 0.2.41 |


核心采用v0.44.0之后的固定开发提交。安装其他版本时，核对H3核心节点、ConvRot量化能力及KJNodes节点是否可用。

## 七份权重

下表目录相对于自己的ComfyUI根目录。完整四模式约60.5 GiB。使用某一任务时按对应主模型和LoRA下载，共享编码器及两个VAE。

| 文件与下载链接 | 放置目录 | 大小约 | 用途 |
|---|---|---:|---|
| [minimax_h3_fl2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors?download=true) | `models/diffusion_models` | 19.53 GiB | 文生、单首帧、首尾帧 |
| [minimax_h3_ref2va_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors?download=true) | `models/diffusion_models` | 19.53 GiB | 多参考 |
| [qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors?download=true) | `models/text_encoders` | 14.61 GiB | 共享编码器 |
| [minimax_h3_video_vae_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors?download=true) | `models/vae` | 2.62 GiB | 视频编解码 |
| [minimax_h3_audio_vae_fp32.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors?download=true) | `models/vae` | 0.56 GiB | 音频编解码 |
| [minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors?download=true) | `models/loras` | 1.82 GiB | 前三种模式八步加速 |
| [minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors](https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors?download=true) | `models/loras` | 1.82 GiB | 多参考八步加速 |

核对任务名fl2v／ref2v、版本、768p和comfyui格式。四套采样均为Euler/simple、8步、LoRA强度1、视频／音频shift 6/3。[基础权重来源](https://huggingface.co/Comfy-Org/MiniMax-H3) · [Turbo权重来源](https://huggingface.co/lightx2v/Minimax-h3-Turbo)

### 下载完整性

[七份权重清单](../models-manifest.json)记录了本机实测文件的字节数、SHA256、下载地址和适用模式。文件取自固定测试环境，上游 main 可能更新。前三种模式共用五份权重，单独使用多参考也只需五份。

从本仓库根目录运行下列命令，替换为包含 main.py 的 ComfyUI 目录。检查工具使用 Python 3.10+ 标准库。默认只读标准模型目录，额外模型路径或重命名文件需手动核对。

```sh
python tools/check_environment.py --comfy "D:/ComfyUI" --mode t2v
python tools/check_environment.py --comfy "D:/ComfyUI" --port 8188 --sha256
```

第一条检查文生文件名和大小。第二条在 ComfyUI 启动后按实际端口运行，检查四套节点注册情况和全部权重内容。哈希需要读取约 60.5 GiB 数据。出现 INCOMPLETE 时查看缺失项。通过检查后仍需执行实际生成验证 CUDA、量化算子和可用显存。

## 节点与启动

安装KJNodes及其requirements，固定环境使用上表提交。需要MiniMaxChunkFeedForward、MiniMaxLowVRAMAttention、ModelMemoryUsageFactorOverride三个节点。单首帧与首尾帧另外使用同一插件的 ImageResizeKJv2。[KJNodes](https://github.com/kijai/ComfyUI-KJNodes)

LoraLoaderModelOnly、H3条件、音视频潜变量拆分、编解码和视频保存来自匹配版本的ComfyUI。

秋叶用户将模型放入整合包内对应目录，通过绘世一键启动。已测环境使用 `--use-ck-attention`。如启用了节点白名单，将 `comfyui-kjnodes` 加入现有列表。已有ComfyUI用户按自己的方式启动，核对CUDA、PyTorch和Comfy Kitchen兼容性。

## 首次导入

导入JSON后核对每个模型文件名。参考模式在LoadImage中上传素材，再按提示词中的Picture编号匹配。图片名称是上传占位提示。

遇到缺失节点时核对核心与KJNodes版本。找不到模型时检查目录、完整文件名与下载校验，再刷新模型列表。量化或注意力算子报错时核对本页软件组合。

## 排查顺序

| 现象 | 检查方法 |
|---|---|
| 图片节点标红 | 首次导入需上传自己的素材，替换所有占位图片 |
| 找不到 PrimitiveInt 或 H3 条件节点 | 对照核心和前端版本，重启后重新导入 |
| 缺少分块或缩放节点 | 核对 KJNodes 版本、启动白名单与导入日志 |
| CUDA 内存不足 | 先恢复 124 帧、单任务、默认尺寸，关闭占用显存的程序。再逐项尝试提高分块，观察耗时 |
| 生成慢且磁盘繁忙 | 检查系统可用内存、换页和后台进程，避免生成同时校验大文件 |
| 排队只见预览 | 确认有声或无声保存节点至少启用一个 |
