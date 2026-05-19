"""图片生成工具函数"""
import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter


# ── 中文字体查找 ──

def find_cjk_font(bold=False):
    """自动查找可用的中文字体路径"""
    font_dir = r"C:\Windows\Fonts"
    preferred = []
    fallback = []
    keywords_bold = ["msyhbd", "heiti", "黑体"]
    keywords_normal = ["msyh", "deng", "等线", "yahei", "雅黑", "simsun", "songti", "宋体",
                       "simhei", "simkai", "kaiti", "楷体", "mingliu", "细明体"]

    for root, dirs, files in os.walk(font_dir):
        for f in files:
            if not (f.lower().endswith('.ttf') or f.lower().endswith('.ttc')):
                continue
            full = os.path.join(root, f)
            lower = f.lower()
            if bold:
                if any(k in lower for k in keywords_bold):
                    preferred.append(full)
                elif any(k in lower for k in keywords_normal):
                    fallback.append(full)
            else:
                if any(k in lower for k in keywords_normal):
                    preferred.append(full)

    for path in preferred:
        try:
            ImageFont.truetype(path, 20)
            return path
        except Exception:
            continue
    for path in fallback:
        try:
            ImageFont.truetype(path, 20)
            return path
        except Exception:
            continue
    for root, dirs, files in os.walk(font_dir):
        for f in files:
            if f.lower().endswith('.ttf') or f.lower().endswith('.ttc'):
                return os.path.join(root, f)
    return None


# ── 渐变背景 ──

def gradient_bg(width, height, c1, c2, direction='vertical'):
    """渐变背景"""
    base = Image.new('RGB', (width, height), c1)
    top = Image.new('RGB', (width, height), c2)
    mask = Image.new('L', (width, height))
    if direction == 'vertical':
        for i in range(height):
            mask.paste(255 * i // height, (0, i, width, i + 1))
    else:
        for i in range(width):
            mask.paste(255 * i // width, (i, 0, i + 1, height))
    base.paste(top, mask)
    return base


# ── 文本工具 ──

def text_size(text, font):
    """获取文本像素尺寸"""
    img = Image.new('RGB', (1, 1))
    d = ImageDraw.Draw(img)
    bbox = d.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def draw_center_text(draw, text, font, y, width, fill):
    """水平居中绘制单行文本"""
    tw, _ = text_size(text, font)
    x = (width - tw) / 2
    draw.text((x, y), text, font=font, fill=fill)


def draw_wrapped_text(draw, text, font, x, y, max_width, fill, line_spacing=4):
    """自动换行绘制文本，返回总高度"""
    lines = []
    for paragraph in text.split('\n'):
        current = ""
        for char in paragraph:
            test = current + char
            tw, _ = text_size(test, font)
            if tw <= max_width:
                current = test
            else:
                if current:
                    lines.append(current)
                current = char
        if current:
            lines.append(current)

    _, th = text_size("测", font)
    for i, line in enumerate(lines):
        draw.text((x, y + i * (th + line_spacing)), line, font=font, fill=fill)
    return len(lines) * (th + line_spacing)


# ── 形状 ──

def draw_circle_marker(draw, cx, cy, radius, fill):
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=fill)


# ── 保存输出 ──

def save_image(img, name, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{output_dir}/{name}_{ts}.png"
    img.save(path, "PNG")
    print(f"图片已保存: {os.path.abspath(path)}")
    # 自动打开
    os.startfile(os.path.abspath(path))
    return path
