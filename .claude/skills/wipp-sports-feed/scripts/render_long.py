"""블로그 글 HTML → 긴 이미지: python3 -I render_long.py post.html long.jpg   (폭 860, 1.5배)"""
import os, subprocess, sys, tempfile
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, out = os.path.abspath(sys.argv[1]), sys.argv[2]; png = tempfile.mktemp(suffix=".png")
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:860,height:1200},deviceScaleFactor:1.5});await p.goto('file://'+process.argv[1]);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],fullPage:true});await b.close()})()"""
subprocess.run(["node", "-e", js, src, png], check=True)
im = Image.open(png).convert("RGB"); im.save(out, quality=88); os.remove(png); print(out, im.size)
