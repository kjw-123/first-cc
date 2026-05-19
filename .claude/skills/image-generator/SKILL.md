---
name: image-generator
description: Python Pillow 图片生成器。用于生成海报、卡片、信息图、文字图片、占位图等。触发场景：用户要求生成图片、制作海报、做卡片、生成图表、画个图、生成二维码等。
license: MIT
metadata:
  author: local
  version: "1.0.0"
---

# Python Pillow 图片生成器

用 Python Pillow 库程序化生成各类图片：海报、卡片、信息图、文字图、图表等。

## 依赖

```bash
pip install Pillow qrcode
```

## 核心模块

```
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor, ImageEnhance
```

## 字体查找

Windows 中文字体路径，按优先级：

```python
import os
FONT_PATHS = []
# 优先使用系统自带中文字体
for root, dirs, files in os.walk(r"C:\Windows\Fonts"):
    for f in files:
        lower = f.lower()
        if lower.endswith('.ttf') or lower.endswith('.ttc'):
            FONT_PATHS.append(os.path.join(root, f))
```

常用中文字体文件名特征：
- 微软雅黑: `msyh`
- 宋体: `simsun`, `songti`
- 黑体: `simhei`
- 楷体: `simkai`, `kaiti`
- 等线: `deng`

## 必须遵循的规则

### 1. 创建画布

```python
# RGBA 模式支持透明度
img = Image.new('RGBA', (width, height), color)

# RGB 用于不需要透明度的场景
img = Image.new('RGB', (width, height), color)
```

### 2. 颜色使用

- 优先用 RGB 元组 `(R, G, B)` 或 RGBA 元组 `(R, G, B, A)`
- 背景色优先选择温色调，参考配色：
  - 暗色暖调: `(45, 42, 46)` 背景, `(199, 91, 73)` 强调色
  - 清新白: `(255, 255, 255)` 背景, `(59, 130, 246)` 强调色
  - 深色专业: `(30, 30, 30)` 背景, `(255, 255, 255)` 文字

### 3. 文字绘制

```python
draw = ImageDraw.Draw(img)
# 加载字体，中文字体必须指定，否则乱码
font = ImageFont.truetype(font_path, size)
draw.text((x, y), "文字", font=font, fill=color)
```

### 4. 绘制形状

```python
draw.rectangle([x1, y1, x2, y2], fill=color, outline=outline_color, width=2)
draw.rounded_rectangle([x1, y1, x2, y2], radius=r, fill=color)
draw.ellipse([x1, y1, x2, y2], fill=color)
draw.line([(x1,y1), (x2,y2)], fill=color, width=2)
draw.polygon([(x1,y1), (x2,y2), (x3,y3)], fill=color)
```

### 5. 文本居中

```python
def draw_centered_text(draw, text, font, y, canvas_width, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    x = (canvas_width - tw) / 2
    draw.text((x, y), text, font=font, fill=fill)
```

### 6. 文本自动换行

```python
def wrap_text(text, font, max_width, draw):
    """按像素宽度自动换行"""
    lines = []
    current_line = ""
    for char in text:
        test_line = current_line + char
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = char
    if current_line:
        lines.append(current_line)
    return lines
```

### 7. 保存输出

- 一律输出到用户当前工作目录下的 `output/` 文件夹
- 格式优先 PNG（无损），需要压缩时用 JPEG quality=95
- 文件名用时间戳: `{类型}_{YYYYMMDD_HHMMSS}.png`

```python
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filepath = f"{output_dir}/{name}_{timestamp}.png"
img.save(filepath, "PNG")
print(f"图片已保存: {filepath}")
```

### 8. 渐变背景

```python
def create_gradient(width, height, color1, color2, direction='vertical'):
    """direction: 'vertical' | 'horizontal'"""
    base = Image.new('RGB', (width, height), color1)
    top = Image.new('RGB', (width, height), color2)
    mask = Image.new('L', (width, height))
    for i in range(height if direction == 'vertical' else width):
        if direction == 'vertical':
            mask.paste((255 * i // height), (0, i, width, i + 1))
        else:
            mask.paste((255 * i // width), (i, 0, i + 1, height))
    base.paste(top, mask)
    return base
```

## 应用场景模板

### A. 海报 / 封面图

- 画布: 800×1200 (竖版) 或 1200×630 (横版社媒)
- 结构: 渐变背景 → 装饰形状 → 标题大字 → 副标题 → 底部装饰线

### B. 信息卡片

- 画布: 600×400 或 800×500
- 结构: 圆角矩形背景 → 左侧色条 → 标题 → 描述文字 → 标签

### C. 文字金句 / 日签

- 画布: 750×1334 (手机壁纸比例)
- 结构: 背景图/纯色 → 半透明遮罩 → 居中金句 → 署名

### D. 数据图表

- 手工绘制柱状图、饼图、折线图
- 使用矩形 + 文字标注
- 配色用一组协调色循环

### E. 二维码 + 图

- 用 `qrcode` 库生成二维码
- 中间嵌入 logo
- 旁边加文字说明

## 使用示例

用户说 "帮我生成一张海报"，你就：

1. 询问尺寸和风格偏好（或直接给默认方案）
2. 在 `output/` 目录下生成图片
3. 告知用户保存路径并用默认图片查看器打开

```python
import os
os.startfile(filepath)  # Windows 上打开图片
```
