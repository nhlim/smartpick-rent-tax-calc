#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 월세 세액공제 계산기"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

def f(size):
    return ImageFont.truetype(FONT, size)

def bold_text(d, xy, text, font, fill, anchor="la", sw=2):
    d.text(xy, text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)

img = Image.new("RGB", (W, H), "#0a3a33")
d = ImageDraw.Draw(img)

top, bot = (10, 58, 51), (19, 122, 103)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 오른쪽 위 황금빛 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(380, 0, -6):
    a = int(30 * (1 - r / 380))
    gd.ellipse([W - 140 - r, -180 - r, W - 140 + r, -180 + r], fill=(240, 180, 41, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(11)
for _ in range(80):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(18, 60)))

# 상단 배지
bx, by, bw, bh = 80, 60, 560, 56
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=28, fill=(255, 255, 255))
# 집 아이콘
hx, hy = bx + 26, by + 12
d.polygon([(hx + 16, hy), (hx + 2, hy + 13), (hx + 30, hy + 13)], fill="#0f6b5c")
d.rectangle([hx + 5, hy + 13, hx + 27, hy + 31], fill="#0f6b5c")
d.rectangle([hx + 13, hy + 19, hx + 19, hy + 31], fill="#f0b429")
d.text((bx + 66, by + bh / 2), "2026년 귀속 연말정산 · 국세청 기준", font=f(24),
       fill="#0f6b5c", anchor="lm")

# 제목
bold_text(d, (78, 148), "월세 세액공제 계산기", f(92), "#ffffff", sw=2)
d.text((80, 270), "내 월세, 연말정산 때 얼마 돌려받을까?", font=f(37), fill="#c3e2d8")

# 하단 결과 카드
cx, cy, cw, ch = 80, 352, 1040, 168
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, fill=(255, 255, 255, 28))
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, outline=(255, 255, 255, 62), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

d.text((cx + 40, cy + 24), "예상 세액공제액 (예시 · 총급여 5,500만 원 이하)", font=f(24), fill="#a8ccc1")
bold_text(d, (cx + 38, cy + 64), "1,428,000원", f(68), "#ffd97a", sw=1)
# 오른쪽 예시 설명
d.text((cx + 470, cy + 56), "월세 70만 원 × 12개월", font=f(28), fill="#e6f3ef")
d.text((cx + 470, cy + 94), "연 840만 원 × 17%", font=f(28), fill="#cde5dd")
d.rounded_rectangle([cx + 470, cy + 130, cx + 700, cy + 164], radius=17, fill=(255, 227, 168))
d.text((cx + 486, cy + 137), "최대 170만 원", font=f(22), fill="#6b4a06")

# 하단 브랜드
d.text((80, 566), "스마트머니 절세노트  ·  smartmoneykr.tistory.com", font=f(23), fill="#8fbdb0")

img.save("/workspace/work/rent-tax-calc/og.png", "PNG", optimize=True)
print("saved", img.size)
