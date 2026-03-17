# Upscayl Batch CLI

本脚本利用 **Upscayl** 内置的 Real-ESRGAN 引擎，通过 Python 实现本地图片的自动化批量高清放大。

## 🚀 功能特点
- **无需联网**：直接调用本地 Upscayl 引擎，隐私安全且速度快。
- **硬件加速**：自动适配 Mac 的 Metal/M系列芯片加速。
- **智能过滤**：自动跳过包含 `upscaled` 字样的图片，防止循环放大。
- **格式支持**：支持 png, jpg, jpeg, webp, bmp, tga。

## 📖 使用方法
1. 确保已安装 **Upscayl.app**（于 `/Applications/` 目录下）。
2. 在终端执行：
   ```bash
   python3 batch_upscale.py [图片文件夹路径]
   ```
   *如果不带路径，默认处理脚本所在目录。*

## 🎨 可选模型
- `upscayl-standard-4x` (默认)
- `digital-art-4x` (插画)
- `ultrasharp-4x` (清晰线条)
- `remacri-4x` (照片)
