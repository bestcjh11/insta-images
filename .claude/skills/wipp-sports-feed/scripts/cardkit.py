"""카드(1080x1350) 그리기 도우미. 작업 스크립트에서:
import sys; sys.path.insert(0, "<스킬폴더>/scripts"); from cardkit import *"""
import math
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
W, H = 1080, 1350
NAVY, LIME, ORANGE = (13, 17, 23), (198, 255, 61), (255, 107, 44)
N = "/usr/share/fonts/truetype/nanum/"; O = "/usr/share/fonts/opentype/"
FONTS = {  # 이름: (파일, ttc 번호)  Noto CJK의 1번이 한국어
    "square": N+"NanumSquareEB.ttf", "squareB": N+"NanumSquareB.ttf", "round": N+"NanumSquareRoundEB.ttf",
    "gothic": N+"NanumGothicExtraBold.ttf", "barun": N+"NanumBarunGothicBold.ttf", "barunR": N+"NanumBarunGothic.ttf",
    "myeongjo": N+"NanumMyeongjoExtraBold.ttf", "myeongjoR": N+"NanumMyeongjo.ttf", "pen": N+"NanumPen.ttf",
    "brush": N+"NanumBrush.ttf", "barunpen": N+"NanumBarunpenB.ttf", "coding": N+"NanumGothicCodingBold.ttf",
    "noto": (O+"noto/NotoSansCJK-Black.ttc", 1), "notoM": (O+"noto/NotoSansCJK-Medium.ttc", 1), "serif": (O+"noto/NotoSerifCJK-Black.ttc", 1),
    "inter": O+"inter/InterDisplay-Black.otf", "interI": O+"inter/InterDisplay-BlackItalic.otf",   # 한글 없음
    "mono": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"}                # 한글 없음
def F(name, size):
    f = FONTS[name]
    return ImageFont.truetype(*((f, size) if isinstance(f, str) else (f[0], size, f[1])))
def emoji(ch, size):
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (180, 180)); ImageDraw.Draw(im).text((90, 90), ch, font=f, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox()); r = size / max(im.size)
    return im.resize((max(1, int(im.width*r)), max(1, int(im.height*r))), Image.LANCZOS)
def tone(im):
    r, g, b = im.convert("RGB").split()
    im = Image.merge("RGB", (r.point(lambda v: min(255, int(v*1.03+2))), g, b.point(lambda v: int(v*.97))))
    return ImageEnhance.Color(im.point(lambda v: v+int((40-v)*.35) if v < 40 else v)).enhance(1.05)
def cover(im, w, h, fx=.5, fy=.5):
    r = max(w/im.width, h/im.height); im = im.resize((math.ceil(im.width*r), math.ceil(im.height*r)), Image.LANCZOS)
    x, y = int((im.width-w)*fx), int((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
def canvas(color=NAVY): return Image.new("RGBA", (W, H), color+(255,))
def grad(c, y0, y1, a0=0, a1=235, color=NAVY):
    """y0~y1을 a0→a1 불투명도로 덮는다. 사진 끝까지 이어야 경계선이 안 생긴다."""
    g = Image.new("L", (1, y1-y0)); [g.putpixel((0, y), int(a0+(a1-a0)*y/(y1-y0))) for y in range(y1-y0)]
    o = Image.new("RGBA", (W, y1-y0), color+(255,)); o.putalpha(g.resize((W, y1-y0))); c.alpha_composite(o, (0, y0))
def text(c, xy, s, font, fill=(255, 255, 255), anchor="la", shadow=170, blur=8, width=None):
    """width를 주면 그 폭을 넘을 때 글자를 줄인다."""
    while width and font.getlength(s) > width and font.size > 12: font = font.font_variant(size=font.size-2)
    if shadow:
        sh = Image.new("RGBA", c.size); ImageDraw.Draw(sh).text((xy[0], xy[1]+4), s, font=font, fill=(0, 0, 0, shadow), anchor=anchor)
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(c).text(xy, s, font=font, fill=fill, anchor=anchor)
def panel(c, box, radius=20, fill=(0, 0, 0, 150), outline=None, width=3):
    o = Image.new("RGBA", c.size); ImageDraw.Draw(o).rounded_rectangle(box, radius, fill=fill, outline=outline, width=width); c.alpha_composite(o)
def save(c, path): c.convert("RGB").save(path, quality=92, subsampling=0)
