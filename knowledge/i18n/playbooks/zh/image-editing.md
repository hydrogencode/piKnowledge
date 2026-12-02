source: a10f0dca3e14
title: 图像：创建、编辑、转换
keywords: image, resim, görsel, fotoğraf, photo, picture, png, jpg, logo, thumbnail, kapak, crop, resize, boyutlandır, wallpaper, poster, resmi, resim çiz, çiz, draw, drawing, illustration, çizim
1. 使用 Pillow (python3-pil) 进行绘图、裁剪和添加文本；使用 ImageMagick (convert 或 magick) 进行快速命令行编辑。
2. 先检查尺寸 (identify FILE 或 Image.open().size)，以确保裁剪和位置保持在图片范围内。
3. 保持纵横比调整大小；对于缩略图，1280x720 是常见的 YouTube 尺寸。
4. 图片上的文本：使用真实的 TTF 字体文件并确保足够的对比度（轮廓或在浅色文本后添加深色框）。
5. 在宣布完成之前查看结果（查看图片）。
陷阱：ImageMagick 的 import 命令用于截屏，在没有显示器的情况下可能会挂起；非常大的图片在树莓派上会占用大量内存。
