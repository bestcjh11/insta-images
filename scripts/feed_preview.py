"""사용법: [IG_USER=<계정ID>] python3 -I scripts/feed_preview.py <새이미지.jpg> <출력.jpg>
최근 게시물 8개를 가져와 새 이미지를 맨 앞(왼쪽 위)에 둔 3x3 피드 미리보기를 만든다.
인스타 프로필 그리드처럼 가운데를 3:4로 잘라 보여준다."""
import os, sys, json, io, urllib.request
from PIL import Image, ImageDraw
IG_USER=os.environ.get("IG_USER","17841457133848153")  # 자전거 계정(balkan_nando): 17841461959973519
API=f"https://graph.facebook.com/v21.0/{IG_USER}/media?fields=media_type,media_url,thumbnail_url&limit=8"
def get(u):
    with urllib.request.urlopen(u, timeout=30) as r: return r.read()
def tile(im, w=360, h=480):
    im=im.convert("RGB"); r=max(w/im.width, h/im.height)
    im=im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2
    return im.crop((x,y,x+w,y+h))
items=[Image.open(sys.argv[1])]
for m in json.loads(get(API))["data"]:
    u=m.get("thumbnail_url") or m.get("media_url")
    try: items.append(Image.open(io.BytesIO(get(u))))
    except Exception as e: items.append(Image.new("RGB",(360,480),(60,60,60)))
g=4; W=360*3+g*2; H=480*3+g*2
out=Image.new("RGB",(W,H),(255,255,255))
for i,im in enumerate(items[:9]):
    out.paste(tile(im),((i%3)*(360+g),(i//3)*(480+g)))
d=ImageDraw.Draw(out); d.rectangle([0,0,359,479],outline=(255,80,80),width=5)
out.save(sys.argv[2],"JPEG",quality=88)
