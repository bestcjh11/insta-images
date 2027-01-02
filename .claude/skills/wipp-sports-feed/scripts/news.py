"""네이트 스포츠 뉴스 읽기.
목록: python3 -I news.py list 20261224 [날짜 ...]     본문: python3 -I news.py read 20261223n00249 [...]"""
import html, re, sys, time, urllib.request
def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    for i in range(5):  # 연결이 가끔 끊긴다
        try: return urllib.request.urlopen(r, timeout=20).read().decode("cp949", "ignore")
        except OSError as e: err = e; time.sleep(1 + i)
    sys.exit(f"읽지 못함: {u} ({err})")
mode, args = sys.argv[1], sys.argv[2:]
for a in args:
    print("==", a)
    if mode == "list":
        s, seen = get(f"https://m.news.nate.com/rank/list?date={a}&mid=s2001&rmode=interest&section=spo"), set()
        for m in re.finditer(r'<a[^>]+href="[^"]*view/(\d{8}n\d+)[^"]*"[^>]*>(.*?)</a>', s, re.S):
            t = html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", m[2]))).strip()
            if t and m[1] not in seen: seen.add(m[1]); print(m[1], t[:110])
        if not seen: print("기사를 찾지 못함 (페이지 구조가 바뀌었는지 확인)")
    else:
        s = get(f"https://m.news.nate.com/view/{a}?sect=spo")
        s = re.sub(r"<(script|style).*?</\1>", "", s, flags=re.S)
        t = html.unescape(re.sub("<[^>]+>", " ", re.sub(r"<br[^>]*>|</p>|</div>", "\n", s)))
        print("\n".join(x.strip() for x in t.split("\n") if len(x.strip()) > 25)[:4000])
