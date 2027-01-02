"""위키미디어 커먼즈 자유 라이선스 사진.
검색: python3 -I commons.py search "검색어" [...]     분류: python3 -I commons.py cat "An Se-young" [...] (검색이 혼잡할 때)     받기: python3 -I commons.py get <폴더> "File:이름.jpg" [...]"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
# 위키미디어 정책상 연락처가 필요하다. 사용자가 공개 인스타 아이디를 쓰기로 정했다(전화번호·이메일 금지)
UA = {"User-Agent": "WippSportsFeed/1.0 (personal non-commercial use; contact: https://www.instagram.com/wipp.sports/)"}
FREE = re.compile(r"^(CC0|Public domain|PDM|CC BY(-SA)? \d)", re.I)   # NC·ND는 걸리지 않음
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            if i == 4: raise SystemExit("커먼즈 호출 제한(429)이 계속됨. 몇 분 뒤 다시 시도: " + u[:120])
            time.sleep(min(60, int(e.headers.get("Retry-After") or 0) or 8 * (i + 1)))
def info(p):
    p = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1920",
         "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription|DateTimeOriginal", **p}
    for i in range(4):
        r = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
        if "busy" not in r.get("error", {}).get("code", ""): break
        time.sleep(8 * (i + 1))
    if "error" in r: sys.exit("커먼즈 오류: " + str(r["error"])[:300])
    for pg in r.get("query", {}).get("pages", {}).values():
        if "imageinfo" not in pg: print("없음:", pg.get("title")); continue
        ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
        v = lambda k: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", m.get(k, {}).get("value", ""))).strip()
        yield pg["title"], ii, v
def line(t, ii, v): return f'{t} | {ii["width"]}x{ii["height"]} | {v("LicenseShortName")} | {v("Artist")[:50]} | {v("DateTimeOriginal")[:10]} | {v("ImageDescription")[:120]}'
if sys.argv[1] == "search":
    for q in sys.argv[2:]:
        print("==", q)
        for t, ii, v in info({"generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": "6", "gsrlimit": "15"}):
            if FREE.match(v("LicenseShortName")): print(line(t, ii, v))
elif sys.argv[1] == "cat":
    for q in sys.argv[2:]:
        print("==", q)
        for t, ii, v in info({"generator": "categorymembers", "gcmtitle": "Category:" + q, "gcmtype": "file", "gcmlimit": "30"}):
            if FREE.match(v("LicenseShortName")): print(line(t, ii, v))
else:
    d = sys.argv[2]; os.makedirs(d, exist_ok=True)
    for t, ii, v in info({"titles": "|".join(sys.argv[3:])}):
        if not FREE.match(v("LicenseShortName")): print("라이선스 제외:", line(t, ii, v)); continue
        f = os.path.join(d, re.sub(r"[^\w.-]+", "_", t[5:])[-90:])
        # API가 주는 썸네일 주소(thumb.wikimedia.org)는 막혀 있어 upload 주소를 직접 만든다
        u = ii["url"].split("?")[0]; w = next((w for w in (1920, 1280, 960, 500, 330, 250) if w < ii["width"]), None)
        if w: u = re.sub(r"/commons/(./../)([^/]+)$", lambda m: f"/commons/thumb/{m[1]}{m[2]}/{w}px-{m[2]}", u)
        if not os.path.exists(f) or not os.path.getsize(f):
            try: b = get(u)
            except (OSError, SystemExit) as e: print("실패(나중에 다시):", t, e); continue
            open(f, "wb").write(b); time.sleep(2)
        print(f, "||", line(t, ii, v))
