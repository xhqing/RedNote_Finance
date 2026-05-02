import os
import math
from PIL import Image, ImageDraw, ImageFont
from typing import Optional

WIDTH = 1080
HEIGHT = 1440
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

FONT_PATHS = [
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Light.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/Library/Fonts/Arial Unicode.ttf",
    "/System/Library/Fonts/Supplemental/Songti.ttc",
]

THEMES = [
    {"bg_top": (255, 154, 158), "bg_bottom": (250, 208, 196), "accent": (220, 80, 90), "card_bg": (255, 255, 255, 230), "text": (60, 50, 55), "sub_text": (120, 100, 110)},
    {"bg_top": (106, 133, 182), "bg_bottom": (186, 200, 230), "accent": (60, 90, 150), "card_bg": (255, 255, 255, 230), "text": (40, 50, 70), "sub_text": (90, 100, 130)},
    {"bg_top": (144, 190, 109), "bg_bottom": (210, 235, 190), "accent": (80, 140, 60), "card_bg": (255, 255, 255, 230), "text": (40, 55, 35), "sub_text": (90, 120, 80)},
    {"bg_top": (255, 183, 77), "bg_bottom": (255, 224, 178), "accent": (210, 130, 30), "card_bg": (255, 255, 255, 230), "text": (70, 50, 30), "sub_text": (140, 110, 70)},
    {"bg_top": (186, 104, 200), "bg_bottom": (230, 190, 235), "accent": (140, 60, 160), "card_bg": (255, 255, 255, 230), "text": (55, 40, 60), "sub_text": (110, 80, 120)},
    {"bg_top": (77, 182, 172), "bg_bottom": (178, 223, 219), "accent": (30, 140, 130), "card_bg": (255, 255, 255, 230), "text": (35, 60, 55), "sub_text": (70, 120, 110)},
    {"bg_top": (239, 108, 137), "bg_bottom": (252, 180, 190), "accent": (200, 60, 90), "card_bg": (255, 255, 255, 230), "text": (65, 40, 50), "sub_text": (130, 80, 95)},
    {"bg_top": (100, 120, 180), "bg_bottom": (180, 195, 230), "accent": (55, 75, 140), "card_bg": (255, 255, 255, 230), "text": (35, 40, 65), "sub_text": (80, 90, 130)},
]


def _find_font() -> str:
    for path in FONT_PATHS:
        if os.path.exists(path):
            return path
    return ""


def _get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    font_path = _find_font()
    if font_path:
        try:
            if bold and "PingFang" in font_path:
                return ImageFont.truetype(font_path, size, index=1)
            return ImageFont.truetype(font_path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def _draw_gradient_bg(draw: ImageDraw.Draw, top_color: tuple, bottom_color: tuple):
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
        g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
        b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))


def _draw_rounded_rect(draw: ImageDraw.Draw, xy: tuple, radius: int, fill: tuple, outline: Optional[tuple] = None, width: int = 0):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def _draw_decorative_circles(draw: ImageDraw.Draw, theme: dict):
    accent = theme["accent"]
    circles = [
        (WIDTH - 120, 80, 60),
        (80, HEIGHT - 150, 45),
        (WIDTH - 200, HEIGHT - 100, 30),
        (150, 100, 25),
    ]
    for cx, cy, r in circles:
        color = (*accent, 40)
        overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        overlay_draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        draw._image.paste(overlay, (0, 0), overlay)


def _wrap_text(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    lines = []
    current_line = ""
    for char in text:
        test_line = current_line + char
        bbox = font.getbbox(test_line)
        if bbox[2] - bbox[0] > max_width:
            if current_line:
                lines.append(current_line)
            current_line = char
        else:
            current_line = test_line
    if current_line:
        lines.append(current_line)
    return lines


def _draw_change_indicator(draw: ImageDraw.Draw, x: int, y: int, value: float, font: ImageFont.FreeTypeFont):
    color = (220, 60, 60) if value >= 0 else (60, 160, 80)
    arrow = "▲" if value >= 0 else "▼"
    sign = "+" if value >= 0 else ""
    text = f"{arrow} {sign}{value:.2f}%"
    draw.text((x, y), text, fill=color, font=font)


def generate_cover_image(date: str, theme: dict) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    card_margin = 80
    card_top = 280
    card_bottom = HEIGHT - 280
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, card_bottom), 40, theme["card_bg"])

    title_font = _get_font(72, bold=True)
    sub_font = _get_font(36)
    date_font = _get_font(32)
    small_font = _get_font(28)

    title = "今日金融市场"
    bbox = title_font.getbbox(title)
    tw = bbox[2] - bbox[0]
    tx = (WIDTH - tw) // 2
    draw.text((tx, 420), title, fill=theme["text"], font=title_font)

    sub = "每日速览"
    bbox = sub_font.getbbox(sub)
    sw = bbox[2] - bbox[0]
    sx = (WIDTH - sw) // 2
    draw.text((sx, 520), sub, fill=theme["sub_text"], font=sub_font)

    line_y = 600
    draw.line([(WIDTH // 2 - 60, line_y), (WIDTH // 2 + 60, line_y)], fill=theme["accent"], width=3)

    bbox = date_font.getbbox(date)
    dw = bbox[2] - bbox[0]
    dx = (WIDTH - dw) // 2
    draw.text((dx, 650), date, fill=theme["sub_text"], font=date_font)

    tips = ["A股指数 · 全球市场 · 热门板块 · 财经要闻"]
    for i, tip in enumerate(tips):
        bbox = small_font.getbbox(tip)
        tw2 = bbox[2] - bbox[0]
        tx2 = (WIDTH - tw2) // 2
        draw.text((tx2, 750 + i * 50), tip, fill=theme["sub_text"], font=small_font)

    brand = "小红书 · 财经速递"
    bbox = small_font.getbbox(brand)
    bw = bbox[2] - bbox[0]
    bx = (WIDTH - bw) // 2
    draw.text((bx, card_bottom - 100), brand, fill=theme["accent"], font=small_font)

    return img.convert("RGB")


def generate_index_image(cn_indices: list[dict], date: str, theme: dict) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    header_font = _get_font(44, bold=True)
    name_font = _get_font(34, bold=True)
    value_font = _get_font(40, bold=True)
    change_font = _get_font(28)
    label_font = _get_font(24)

    card_margin = 60
    card_top = 120
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, HEIGHT - 80), 36, theme["card_bg"])

    draw.text((card_margin + 50, card_top + 40), "📊 A股主要指数", fill=theme["text"], font=header_font)
    draw.line([(card_margin + 50, card_top + 100), (WIDTH - card_margin - 50, card_top + 100)], fill=(*theme["accent"], 100), width=2)

    y = card_top + 130
    for idx in cn_indices:
        name = idx["name"]
        close = idx["close"]
        change_pct = idx["change_pct"]

        _draw_rounded_rect(draw, (card_margin + 40, y, WIDTH - card_margin - 40, y + 160), 20, (248, 248, 252, 200))

        draw.text((card_margin + 70, y + 15), name, fill=theme["text"], font=name_font)

        color = (220, 60, 60) if change_pct >= 0 else (60, 160, 80)
        close_str = f"{close:,.2f}"
        draw.text((card_margin + 70, y + 65), close_str, fill=color, font=value_font)

        _draw_change_indicator(draw, card_margin + 70, y + 120, change_pct, change_font)

        change_val = idx["change"]
        sign = "+" if change_val >= 0 else ""
        val_text = f"{sign}{change_val:.2f}"
        bbox = change_font.getbbox(val_text)
        vw = bbox[2] - bbox[0]
        draw.text((WIDTH - card_margin - 60 - vw, y + 120), val_text, fill=color, font=change_font)

        y += 180

    date_bbox = label_font.getbbox(date)
    date_w = date_bbox[2] - date_bbox[0]
    draw.text(((WIDTH - date_w) // 2, HEIGHT - 70), date, fill=theme["sub_text"], font=label_font)

    return img.convert("RGB")


def generate_global_index_image(global_indices: list[dict], date: str, theme: dict) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    header_font = _get_font(44, bold=True)
    name_font = _get_font(32, bold=True)
    value_font = _get_font(36, bold=True)
    change_font = _get_font(26)
    label_font = _get_font(24)

    card_margin = 60
    card_top = 120
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, HEIGHT - 80), 36, theme["card_bg"])

    draw.text((card_margin + 50, card_top + 40), "🌍 全球市场指数", fill=theme["text"], font=header_font)
    draw.line([(card_margin + 50, card_top + 100), (WIDTH - card_margin - 50, card_top + 100)], fill=(*theme["accent"], 100), width=2)

    y = card_top + 130
    for idx in global_indices:
        name = idx["name"]
        close = idx["close"]
        change_pct = idx["change_pct"]

        _draw_rounded_rect(draw, (card_margin + 40, y, WIDTH - card_margin - 40, y + 140), 20, (248, 248, 252, 200))

        draw.text((card_margin + 70, y + 15), name, fill=theme["text"], font=name_font)

        color = (220, 60, 60) if change_pct >= 0 else (60, 160, 80)
        close_str = f"{close:,.2f}"
        draw.text((card_margin + 70, y + 60), close_str, fill=color, font=value_font)

        _draw_change_indicator(draw, card_margin + 70, y + 105, change_pct, change_font)

        y += 160

    date_bbox = label_font.getbbox(date)
    date_w = date_bbox[2] - date_bbox[0]
    draw.text(((WIDTH - date_w) // 2, HEIGHT - 70), date, fill=theme["sub_text"], font=label_font)

    return img.convert("RGB")


def generate_sector_image(sectors: list[dict], date: str, theme: dict, page: int = 0) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    header_font = _get_font(44, bold=True)
    name_font = _get_font(30, bold=True)
    pct_font = _get_font(32, bold=True)
    detail_font = _get_font(24)
    label_font = _get_font(24)
    rank_font = _get_font(28, bold=True)

    card_margin = 60
    card_top = 120
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, HEIGHT - 80), 36, theme["card_bg"])

    title = "🔥 热门概念板块" if page == 0 else "🔥 热门概念板块(续)"
    draw.text((card_margin + 50, card_top + 40), title, fill=theme["text"], font=header_font)
    draw.line([(card_margin + 50, card_top + 100), (WIDTH - card_margin - 50, card_top + 100)], fill=(*theme["accent"], 100), width=2)

    start = page * 5
    end = min(start + 5, len(sectors))
    page_sectors = sectors[start:end]

    y = card_top + 130
    for i, sec in enumerate(page_sectors):
        rank = start + i + 1
        _draw_rounded_rect(draw, (card_margin + 40, y, WIDTH - card_margin - 40, y + 150), 20, (248, 248, 252, 200))

        rank_colors = [(255, 215, 0), (192, 192, 192), (205, 127, 50)]
        rank_color = rank_colors[rank - 1] if rank <= 3 else theme["accent"]
        _draw_rounded_rect(draw, (card_margin + 55, y + 20, card_margin + 95, y + 60), 12, (*rank_color, 200))
        draw.text((card_margin + 65, y + 22), f"#{rank}", fill=(255, 255, 255), font=rank_font)

        draw.text((card_margin + 115, y + 20), sec["name"], fill=theme["text"], font=name_font)

        change_pct = sec["change_pct"]
        color = (220, 60, 60) if change_pct >= 0 else (60, 160, 80)
        sign = "+" if change_pct >= 0 else ""
        pct_text = f"{sign}{change_pct:.2f}%"
        bbox = pct_font.getbbox(pct_text)
        pw = bbox[2] - bbox[0]
        draw.text((WIDTH - card_margin - 60 - pw, y + 20), pct_text, fill=color, font=pct_font)

        up = sec.get("up_count", 0)
        down = sec.get("down_count", 0)
        detail = f"上涨 {up} 家 · 下跌 {down} 家"
        draw.text((card_margin + 115, y + 70), detail, fill=theme["sub_text"], font=detail_font)

        bar_x = card_margin + 115
        bar_y = y + 110
        bar_w = WIDTH - card_margin - 175
        bar_h = 12
        total = up + down if (up + down) > 0 else 1
        up_ratio = up / total
        _draw_rounded_rect(draw, (bar_x, bar_y, bar_x + bar_w, bar_y + bar_h), 6, (230, 230, 235))
        if up_ratio > 0:
            _draw_rounded_rect(draw, (bar_x, bar_y, bar_x + int(bar_w * up_ratio), bar_y + bar_h), 6, color)

        y += 170

    date_bbox = label_font.getbbox(date)
    date_w = date_bbox[2] - date_bbox[0]
    draw.text(((WIDTH - date_w) // 2, HEIGHT - 70), date, fill=theme["sub_text"], font=label_font)

    return img.convert("RGB")


def generate_news_image(news: dict, index: int, total: int, date: str, theme: dict) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    header_font = _get_font(38, bold=True)
    title_font = _get_font(36, bold=True)
    content_font = _get_font(28)
    source_font = _get_font(24)
    label_font = _get_font(22)

    card_margin = 60
    card_top = 120
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, HEIGHT - 80), 36, theme["card_bg"])

    tag = f"📰 财经要闻 {index}/{total}"
    draw.text((card_margin + 50, card_top + 40), tag, fill=theme["accent"], font=header_font)
    draw.line([(card_margin + 50, card_top + 95), (WIDTH - card_margin - 50, card_top + 95)], fill=(*theme["accent"], 100), width=2)

    title = news.get("title", "")
    title_lines = _wrap_text(title, title_font, WIDTH - 2 * card_margin - 120)
    y = card_top + 130
    for line in title_lines[:3]:
        draw.text((card_margin + 60, y), line, fill=theme["text"], font=title_font)
        y += 55

    y += 30
    draw.line([(card_margin + 60, y), (WIDTH - card_margin - 60, y)], fill=(*theme["accent"], 60), width=1)
    y += 30

    content = news.get("content", "")
    if len(content) > 300:
        content = content[:300] + "..."
    content_lines = _wrap_text(content, content_font, WIDTH - 2 * card_margin - 120)
    for line in content_lines[:12]:
        draw.text((card_margin + 60, y), line, fill=theme["sub_text"], font=content_font)
        y += 45

    source = news.get("source", "")
    time_str = news.get("time", "")
    source_text = f"来源: {source}  {time_str}"
    draw.text((card_margin + 60, HEIGHT - 160), source_text, fill=theme["sub_text"], font=source_font)

    page_text = f"{index} / {total}"
    bbox = label_font.getbbox(page_text)
    pw = bbox[2] - bbox[0]
    draw.text((WIDTH - card_margin - 60 - pw, HEIGHT - 160), page_text, fill=theme["accent"], font=label_font)

    date_bbox = label_font.getbbox(date)
    date_w = date_bbox[2] - date_bbox[0]
    draw.text(((WIDTH - date_w) // 2, HEIGHT - 70), date, fill=theme["sub_text"], font=label_font)

    return img.convert("RGB")


def generate_ending_image(date: str, theme: dict) -> Image.Image:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    _draw_gradient_bg(draw, theme["bg_top"], theme["bg_bottom"])
    _draw_decorative_circles(draw, theme)

    card_margin = 100
    card_top = 350
    card_bottom = HEIGHT - 350
    _draw_rounded_rect(draw, (card_margin, card_top, WIDTH - card_margin, card_bottom), 40, theme["card_bg"])

    title_font = _get_font(52, bold=True)
    sub_font = _get_font(30)
    small_font = _get_font(26)

    title = "感谢阅读"
    bbox = title_font.getbbox(title)
    tw = bbox[2] - bbox[0]
    draw.text(((WIDTH - tw) // 2, card_top + 80), title, fill=theme["text"], font=title_font)

    line_y = card_top + 160
    draw.line([(WIDTH // 2 - 40, line_y), (WIDTH // 2 + 40, line_y)], fill=theme["accent"], width=3)

    tips = [
        "💡 投资有风险，入市需谨慎",
        "📊 数据仅供参考，不构成投资建议",
        "🔔 关注我，每日获取市场速递",
    ]
    y = card_top + 200
    for tip in tips:
        bbox = sub_font.getbbox(tip)
        tw2 = bbox[2] - bbox[0]
        draw.text(((WIDTH - tw2) // 2, y), tip, fill=theme["sub_text"], font=sub_font)
        y += 55

    brand = "小红书 · 财经速递"
    bbox = small_font.getbbox(brand)
    bw = bbox[2] - bbox[0]
    draw.text(((WIDTH - bw) // 2, card_bottom - 80), brand, fill=theme["accent"], font=small_font)

    return img.convert("RGB")


def generate_all_images(finance_data: dict) -> list[str]:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    date = finance_data.get("date", "")
    cn_indices = finance_data.get("cn_indices", [])
    global_indices = finance_data.get("global_indices", [])
    news = finance_data.get("news", [])
    sectors = finance_data.get("sectors", [])

    image_paths = []
    theme_idx = 0

    def next_theme():
        nonlocal theme_idx
        t = THEMES[theme_idx % len(THEMES)]
        theme_idx += 1
        return t

    cover = generate_cover_image(date, next_theme())
    path = os.path.join(OUTPUT_DIR, "01_cover.png")
    cover.save(path, quality=95)
    image_paths.append(path)

    if cn_indices:
        idx_img = generate_index_image(cn_indices, date, next_theme())
        path = os.path.join(OUTPUT_DIR, "02_cn_indices.png")
        idx_img.save(path, quality=95)
        image_paths.append(path)

    if global_indices:
        g_idx_img = generate_global_index_image(global_indices, date, next_theme())
        path = os.path.join(OUTPUT_DIR, "03_global_indices.png")
        g_idx_img.save(path, quality=95)
        image_paths.append(path)

    if sectors:
        sector_pages = math.ceil(len(sectors) / 5)
        for page in range(min(sector_pages, 2)):
            sec_img = generate_sector_image(sectors, date, next_theme(), page)
            path = os.path.join(OUTPUT_DIR, f"04_sectors_{page + 1}.png")
            sec_img.save(path, quality=95)
            image_paths.append(path)

    if news:
        news_count = min(len(news), 5)
        for i in range(news_count):
            news_img = generate_news_image(news[i], i + 1, news_count, date, next_theme())
            path = os.path.join(OUTPUT_DIR, f"05_news_{i + 1}.png")
            news_img.save(path, quality=95)
            image_paths.append(path)

    ending = generate_ending_image(date, next_theme())
    path = os.path.join(OUTPUT_DIR, "06_ending.png")
    ending.save(path, quality=95)
    image_paths.append(path)

    return image_paths
